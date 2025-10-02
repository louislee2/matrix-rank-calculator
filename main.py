"""
矩阵秩计算器 - Android版本
使用 Kivy 框架开发

打包为APK的步骤：
1. 安装 buildozer: pip install buildozer
2. 在项目目录运行: buildozer init
3. 编辑 buildozer.spec 文件配置应用信息
4. 运行: buildozer -v android debug
5. APK文件将在 bin/ 目录下生成
"""

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup
from kivy.graphics import Color, RoundedRectangle
from kivy.metrics import dp
from kivy.core.window import Window
import numpy as np

# 设置窗口背景色
Window.clearcolor = (0.941, 0.957, 0.973, 1)


class RoundedButton(Button):
    """圆角按钮"""
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.background_normal = ''
        self.background_color = (0.388, 0.400, 0.945, 1)  # #6366f1
        self.color = (1, 1, 1, 1)
        self.bold = True
        self.size_hint_y = None
        self.height = dp(50)


class MatrixRankCalculator(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.padding = dp(15)
        self.spacing = dp(15)
        
        self.entries = []
        self.current_rows = 3
        self.current_cols = 3
        
        self.build_ui()
        self.generate_matrix_inputs()

    def build_ui(self):
        # 标题栏
        title_layout = BoxLayout(size_hint_y=None, height=dp(70))
        with title_layout.canvas.before:
            Color(0.388, 0.400, 0.945, 1)  # #6366f1
            self.title_rect = RoundedRectangle(
                pos=title_layout.pos,
                size=title_layout.size,
                radius=[dp(10)]
            )
        title_layout.bind(pos=self.update_rect, size=self.update_rect)
        
        title_label = Label(
            text='🔢 矩阵秩计算器',
            font_size=dp(24),
            bold=True,
            color=(1, 1, 1, 1)
        )
        title_layout.add_widget(title_label)
        self.add_widget(title_layout)

        # 设置区域
        settings_card = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            height=dp(120),
            padding=dp(15),
            spacing=dp(10)
        )
        with settings_card.canvas.before:
            Color(1, 1, 1, 1)
            self.settings_rect = RoundedRectangle(
                pos=settings_card.pos,
                size=settings_card.size,
                radius=[dp(10)]
            )
        settings_card.bind(pos=self.update_settings_rect, 
                          size=self.update_settings_rect)

        settings_title = Label(
            text='⚙️ 矩阵设置',
            font_size=dp(16),
            bold=True,
            color=(0.118, 0.161, 0.231, 1),
            size_hint_y=None,
            height=dp(30),
            halign='left'
        )
        settings_title.bind(size=settings_title.setter('text_size'))
        settings_card.add_widget(settings_title)

        # 行列设置
        size_layout = BoxLayout(size_hint_y=None, height=dp(40), spacing=dp(10))
        
        size_layout.add_widget(Label(
            text='行数:',
            size_hint_x=0.2,
            color=(0.278, 0.337, 0.412, 1)
        ))
        
        self.row_spinner = Spinner(
            text='3',
            values=[str(i) for i in range(1, 11)],
            size_hint_x=0.3
        )
        size_layout.add_widget(self.row_spinner)
        
        size_layout.add_widget(Label(
            text='列数:',
            size_hint_x=0.2,
            color=(0.278, 0.337, 0.412, 1)
        ))
        
        self.col_spinner = Spinner(
            text='3',
            values=[str(i) for i in range(1, 11)],
            size_hint_x=0.3
        )
        size_layout.add_widget(self.col_spinner)
        
        settings_card.add_widget(size_layout)

        # 生成按钮
        generate_btn = RoundedButton(text='📊 生成矩阵')
        generate_btn.bind(on_press=lambda x: self.generate_matrix_inputs())
        settings_card.add_widget(generate_btn)
        
        self.add_widget(settings_card)

        # 矩阵输入区域标题
        matrix_title = Label(
            text='📝 矩阵输入',
            font_size=dp(16),
            bold=True,
            color=(0.118, 0.161, 0.231, 1),
            size_hint_y=None,
            height=dp(30),
            halign='left'
        )
        matrix_title.bind(size=matrix_title.setter('text_size'))
        self.add_widget(matrix_title)

        # 矩阵输入滚动区域
        scroll = ScrollView(size_hint=(1, 0.4))
        self.matrix_grid = GridLayout(
            cols=1,
            spacing=dp(5),
            size_hint_y=None,
            padding=dp(10)
        )
        self.matrix_grid.bind(minimum_height=self.matrix_grid.setter('height'))
        scroll.add_widget(self.matrix_grid)
        self.add_widget(scroll)

        # 操作按钮
        button_layout = BoxLayout(
            size_hint_y=None,
            height=dp(60),
            spacing=dp(10)
        )
        
        calc_btn = RoundedButton(text='✨ 计算秩')
        calc_btn.background_color = (0.063, 0.725, 0.506, 1)  # #10b981
        calc_btn.bind(on_press=lambda x: self.calculate_rank())
        button_layout.add_widget(calc_btn)
        
        clear_btn = RoundedButton(text='🔄 重置')
        clear_btn.background_color = (0.961, 0.620, 0.043, 1)  # #f59e0b
        clear_btn.bind(on_press=lambda x: self.clear_matrix())
        button_layout.add_widget(clear_btn)
        
        self.add_widget(button_layout)

        # 结果显示区域
        self.result_card = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            height=dp(180),
            padding=dp(15),
            spacing=dp(10)
        )
        with self.result_card.canvas.before:
            Color(0.941, 0.976, 1, 1)  # #f0f9ff
            self.result_rect = RoundedRectangle(
                pos=self.result_card.pos,
                size=self.result_card.size,
                radius=[dp(10)]
            )
        self.result_card.bind(pos=self.update_result_rect,
                             size=self.update_result_rect)
        
        self.result_label = Label(
            text='💡\n\n请输入矩阵数据\n然后点击计算按钮',
            font_size=dp(14),
            color=(0.012, 0.412, 0.631, 1),
            halign='center'
        )
        self.result_label.bind(size=self.result_label.setter('text_size'))
        self.result_card.add_widget(self.result_label)
        
        self.add_widget(self.result_card)

    def update_rect(self, instance, value):
        self.title_rect.pos = instance.pos
        self.title_rect.size = instance.size

    def update_settings_rect(self, instance, value):
        self.settings_rect.pos = instance.pos
        self.settings_rect.size = instance.size

    def update_result_rect(self, instance, value):
        self.result_rect.pos = instance.pos
        self.result_rect.size = instance.size

    def generate_matrix_inputs(self):
        """生成矩阵输入框"""
        self.matrix_grid.clear_widgets()
        self.entries = []
        
        try:
            rows = int(self.row_spinner.text)
            cols = int(self.col_spinner.text)
            
            self.current_rows = rows
            self.current_cols = cols
            
            for i in range(rows):
                row_layout = BoxLayout(
                    size_hint_y=None,
                    height=dp(50),
                    spacing=dp(5)
                )
                row_entries = []
                
                for j in range(cols):
                    entry = TextInput(
                        text='0',
                        multiline=False,
                        input_filter='float',
                        font_size=dp(14),
                        halign='center'
                    )
                    row_layout.add_widget(entry)
                    row_entries.append(entry)
                
                self.entries.append(row_entries)
                self.matrix_grid.add_widget(row_layout)
                
        except ValueError:
            self.show_error('错误', '请输入有效的数值!')

    def calculate_rank(self):
        """计算矩阵的秩"""
        if not self.entries:
            self.show_error('警告', '请先生成矩阵输入框!')
            return
        
        try:
            matrix = []
            for row_entries in self.entries:
                row = [float(entry.text) for entry in row_entries]
                matrix.append(row)
            
            matrix = np.array(matrix)
            rank = np.linalg.matrix_rank(matrix)
            rows, cols = matrix.shape
            
            is_full_rank = rank == min(rows, cols)
            
            result_text = f'''📊 计算结果
            
矩阵的秩: {rank}

📐 矩阵维度: {rows} × {cols}
📊 秩值: {rank}
{'✓ 满秩矩阵' if is_full_rank else '✗ 非满秩矩阵'}

秩是矩阵线性无关行/列的最大数目'''
            
            self.result_label.text = result_text
            
        except ValueError:
            self.show_error('错误', '请确保所有输入都是有效的数字!')
        except Exception as e:
            self.show_error('错误', f'计算出错: {str(e)}')

    def clear_matrix(self):
        """清空矩阵"""
        for row_entries in self.entries:
            for entry in row_entries:
                entry.text = '0'
        
        self.result_label.text = '💡\n\n请输入矩阵数据\n然后点击计算按钮'

    def show_error(self, title, message):
        """显示错误对话框"""
        content = BoxLayout(orientation='vertical', padding=dp(10), spacing=dp(10))
        content.add_widget(Label(text=message))
        
        popup = Popup(
            title=title,
            content=content,
            size_hint=(0.8, 0.3)
        )
        
        close_btn = Button(text='关闭', size_hint_y=None, height=dp(40))
        close_btn.bind(on_press=popup.dismiss)
        content.add_widget(close_btn)
        
        popup.open()


class MatrixRankApp(App):
    def build(self):
        self.title = '矩阵秩计算器'
        return MatrixRankCalculator()


if __name__ == '__main__':
    MatrixRankApp().run()
