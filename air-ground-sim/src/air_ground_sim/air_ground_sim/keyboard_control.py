"""Focused keyboard control for the simulated mecanum rover."""

import math
import signal

from geometry_msgs.msg import Twist
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtWidgets import QApplication, QGridLayout, QLabel, QWidget
import rclpy
from rclpy.signals import SignalHandlerOptions


KEYS = {
    Qt.Key_Q: '左旋', Qt.Key_W: '前进', Qt.Key_E: '右旋',
    Qt.Key_A: '左移', Qt.Key_S: '后退', Qt.Key_D: '右移',
}


def velocity(keys, speed):
    command = Twist()
    forward = (Qt.Key_W in keys) - (Qt.Key_S in keys)
    left = (Qt.Key_A in keys) - (Qt.Key_D in keys)
    scale = speed / max(1.0, math.hypot(forward, left))
    command.linear.x = forward * scale
    command.linear.y = left * scale
    command.angular.z = 1.0 * ((Qt.Key_Q in keys) - (Qt.Key_E in keys))
    return command


class DrivePanel(QWidget):
    def __init__(self, node):
        super().__init__()
        self.publisher = node.create_publisher(Twist, '/ground/cmd_vel', 1)
        speed = node.declare_parameter('rover_speed_mps', 0.35).value
        self.speed = max(0.0, min(speed, 0.6))
        self.held = set()
        self.setWindowTitle('麦轮遥控 · WASD')
        self.setWindowFlag(Qt.WindowStaysOnTopHint)
        self.setFocusPolicy(Qt.StrongFocus)
        self.setStyleSheet('''
            QWidget { background: #141c26; color: #ebf2fa; font: 14px "Noto Sans CJK SC"; }
            QLabel#status { font-size: 16px; font-weight: bold; color: #72e3c4; }
            QLabel#speed { color: #b9cadc; }
            QLabel[key] { background: #243242; border: 1px solid #41546a;
                          border-radius: 8px; padding: 7px; }
            QLabel[key="down"] { background: #72e3c4; border-color: #72e3c4; color: #101e27; }
            QLabel#brake[key="down"] { background: #ffb458; border-color: #ffb458; }
        ''')
        layout = QGridLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(8)
        self.status = QLabel('点击窗口接管')
        self.status.setObjectName('status')
        layout.addWidget(self.status, 0, 0, 1, 2)
        speed_label = QLabel(f'{self.speed:.2f} m/s')
        speed_label.setObjectName('speed')
        layout.addWidget(speed_label, 0, 2, Qt.AlignRight)
        self.labels = {}
        for index, (key, action) in enumerate(KEYS.items()):
            label = QLabel(f'<b style="font-size:20px">{chr(key)}</b><br>{action}')
            label.setMinimumWidth(68)
            layout.addWidget(label, 1 + index // 3, index % 3)
            self.labels[key] = label
        brake = QLabel('<b>SPACE</b>　刹车')
        brake.setObjectName('brake')
        layout.addWidget(brake, 3, 0, 1, 3)
        self.labels[Qt.Key_Space] = brake
        for label in self.labels.values():
            label.setAlignment(Qt.AlignCenter)
            label.setProperty('key', 'up')
        layout.setSizeConstraint(QGridLayout.SetFixedSize)
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.send)
        self.timer.start(50)

    def send(self):
        self.publisher.publish(velocity(self.held, self.speed))

    def refresh(self):
        self.send()
        for key, label in self.labels.items():
            label.setProperty('key', 'down' if key in self.held else 'up')
            label.style().unpolish(label)
            label.style().polish(label)
        if not self.hasFocus():
            self.status.setText('点击窗口接管')
        elif Qt.Key_Space in self.held:
            self.status.setText('已刹车')
        else:
            actions = [action for key, action in KEYS.items() if key in self.held]
            self.status.setText(' + '.join(actions) or '松键停车')

    def keyPressEvent(self, event):
        key = event.key()
        if event.isAutoRepeat() or key not in self.labels or not self.hasFocus():
            return
        if Qt.Key_Space in self.held:
            return
        if key == Qt.Key_Space:
            self.held.clear()
        self.held.add(key)
        self.refresh()

    def keyReleaseEvent(self, event):
        if not event.isAutoRepeat() and event.key() in self.held:
            self.held.remove(event.key())
            self.refresh()

    def focusInEvent(self, event):
        super().focusInEvent(event)
        self.refresh()

    def focusOutEvent(self, event):
        super().focusOutEvent(event)
        self.held.clear()
        self.refresh()


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)
    node = rclpy.create_node('mecanum_keyboard')
    panel = None
    try:
        app = QApplication([])
        # Let the Qt event loop finish before tearing down the velocity publisher.
        for sig in (signal.SIGINT, signal.SIGTERM):
            signal.signal(sig, lambda *_: app.quit())
        panel = DrivePanel(node)
        panel.show()
        app.exec_()
    finally:
        if panel is not None and rclpy.ok():
            panel.held.clear()
            panel.send()
        node.destroy_node()
        rclpy.try_shutdown()
