from pynput import mouse, keyboard
from pynput.mouse import Button
import time
import threading

# 鼠标操作序列
# 格式: (操作类型, 按键, 等待时间)
# 操作类型: 'down' 或 'up'
MOUSE_SEQUENCE = [
    ('down', Button.left, 0.18),
    ('down', Button.right, 0.18),
    ('up', Button.left, 0.03),
    ('up', Button.right, 0.06),
    ('down', Button.left, 0.15),
    ('down', Button.right, 0.1),
    ('up', Button.right, 0.03),
    ('up', Button.left, 0.06),
    ('down', Button.left, 0.03),
    ('up', Button.left, 0.03),
    ('down', Button.left, 0.03),
    ('up', Button.left, 1.06),
]

class MouseMacro:
    def __init__(self):
        self.running = False
        self.stop_event = threading.Event()
        self.macro_thread = None
        self.mouse_controller = mouse.Controller()
        
    def execute_sequence(self):
        """执行一次鼠标操作序列"""
        while not self.stop_event.is_set():
            for action, button, wait_time in MOUSE_SEQUENCE:
                if self.stop_event.is_set():
                    break
                    
                if action == 'down':
                    self.mouse_controller.press(button)
                else:
                    self.mouse_controller.release(button)
                    
                # 等待指定时间
                time.sleep(wait_time)
    
    def start(self):
        """开始执行宏"""
        if not self.running:
            self.running = True
            self.stop_event.clear()
            self.macro_thread = threading.Thread(target=self.execute_sequence)
            self.macro_thread.daemon = True
            self.macro_thread.start()
            print("宏已启动")
    
    def stop(self):
        """停止执行宏"""
        if self.running:
            self.stop_event.set()
            self.running = False
            # 释放所有鼠标按键，防止卡住
            self.mouse_controller.release(Button.left)
            self.mouse_controller.release(Button.right)
            print("宏已停止")

def main():
    macro = MouseMacro()
    
    def on_press(key):
        try:
            # 检测 R 键按下
            if key.char.lower() == 'r' and not macro.running:
                macro.start()
        except AttributeError:
            pass
    
    def on_release(key):
        try:
            # 检测 R 键抬起
            if key.char.lower() == 'r':
                macro.stop()
        except AttributeError:
            pass
    
    print("鼠标宏已启动！按住 R 键执行宏，松开 R 键停止")
    print("按 Ctrl+C 退出程序")
    
    # 创建键盘监听器
    with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
        listener.join()

if __name__ == "__main__":
    main()