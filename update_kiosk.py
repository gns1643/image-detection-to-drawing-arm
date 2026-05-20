import re

file_path = "user_gui_kiosk_v3.py"
with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Palette Update
content = content.replace(
    'C_CYAN_DARK = "#2593b8"',
    'C_CYAN_HOVER = "#52cbf0"\nC_CYAN_DARK = "#2593b8"'
)
content = content.replace(
    'C_SCARLET_DARK = "#c94026"',
    'C_SCARLET_HOVER = "#ff6b4a"\nC_SCARLET_DARK = "#c94026"'
)

# btn_capture
content = content.replace('background-color: #ff6b4a;', 'background-color: {C_SCARLET_HOVER};')

# btn_retake
btn_retake_old = '''        btn_retake.setStyleSheet(f"""
            QPushButton {{
                background-color: {C_BLACK}; 
                color: {C_WHITE}; 
                font-size: 35px; 
                font-weight: bold; 
                border-radius: 10px;
                border: 2px solid {C_CYAN};
            }}
            QPushButton:hover {{
                background-color: {C_CYAN};
                color: {C_BLACK};
            }}
            QPushButton:pressed {{
                background-color: {C_CYAN_DARK};
                padding-top: 5px;
            }}
        """)'''
btn_retake_new = '''        btn_retake.setStyleSheet(f"""
            QPushButton {{
                background-color: {C_BLACK}; 
                color: {C_WHITE}; 
                font-size: 35px; 
                font-weight: bold; 
                border-radius: 10px;
                border: 2px solid {C_CYAN};
            }}
            QPushButton:hover {{
                background-color: #4a4a52;
            }}
            QPushButton:pressed {{
                background-color: #000000;
                padding-top: 5px;
            }}
        """)'''
content = content.replace(btn_retake_old, btn_retake_new)

# btn_approve
btn_approve_old = '''        btn_approve.setStyleSheet(f"""
            QPushButton {{
                background-color: {C_SCARLET}; 
                color: {C_WHITE}; 
                font-size: 35px; 
                font-weight: bold; 
                border-radius: 10px;
            }}
            QPushButton:hover {{
                background-color: {C_CYAN};
            }}
            QPushButton:pressed {{
                background-color: {C_SCARLET_DARK};
                padding-top: 5px;
            }}
        """)'''
btn_approve_new = '''        btn_approve.setStyleSheet(f"""
            QPushButton {{
                background-color: {C_SCARLET}; 
                color: {C_WHITE}; 
                font-size: 35px; 
                font-weight: bold; 
                border-radius: 10px;
            }}
            QPushButton:hover {{
                background-color: {C_SCARLET_HOVER};
            }}
            QPushButton:pressed {{
                background-color: {C_SCARLET_DARK};
                padding-top: 5px;
            }}
        """)'''
content = content.replace(btn_approve_old, btn_approve_new)

# pen selection
pen_old = '''        for idx, pen_name in enumerate(config.PEN_PRESETS.keys()):
            btn = QPushButton(pen_name)
            btn.setFixedSize(280, 220)
            btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: {pen_colors[idx % len(pen_colors)]}; 
                    color: {C_WHITE if pen_colors[idx%len(pen_colors)] != C_CYAN else C_BLACK}; 
                    font-size: 34px; 
                    font-weight: bold; 
                    border-radius: 20px;
                    border: 2px solid {C_WHITE};
                }}
                QPushButton:hover {{
                    border: 4px solid {C_WHITE};
                    background-color: {C_CYAN if pen_colors[idx%len(pen_colors)] != C_CYAN else C_SCARLET};
                    color: {C_BLACK if pen_colors[idx%len(pen_colors)] != C_CYAN else C_WHITE};
                }}
                QPushButton:pressed {{
                    padding-top: 5px;
                }}
            """)'''
pen_new = '''        pen_hover_colors = [C_CYAN_HOVER, C_SCARLET_HOVER, "#4a4a52"]
        pen_dark_colors = [C_CYAN_DARK, C_SCARLET_DARK, "#000000"]
        
        for idx, pen_name in enumerate(config.PEN_PRESETS.keys()):
            btn = QPushButton(pen_name)
            btn.setFixedSize(280, 220)
            base_c = pen_colors[idx % len(pen_colors)]
            hov_c = pen_hover_colors[idx % len(pen_hover_colors)]
            dark_c = pen_dark_colors[idx % len(pen_dark_colors)]
            text_c = C_WHITE if base_c != C_CYAN else C_BLACK
            
            btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: {base_c}; 
                    color: {text_c}; 
                    font-size: 34px; 
                    font-weight: bold; 
                    border-radius: 20px;
                    border: 2px solid {C_WHITE};
                }}
                QPushButton:hover {{
                    border: 4px solid {C_WHITE};
                    background-color: {hov_c};
                }}
                QPushButton:pressed {{
                    background-color: {dark_c};
                    padding-top: 5px;
                }}
            """)'''
content = content.replace(pen_old, pen_new)

# btn_back (there are multiple, but they share the same style)
btn_back_old = '''        btn_back.setStyleSheet(f"""
            QPushButton {{
                background-color: {C_DARK_BG};
                color: {C_WHITE};
                font-size: 24px;
                font-weight: bold;
                border-radius: 10px;
                border: 2px solid {C_CYAN};
            }}
            QPushButton:hover {{
                background-color: {C_CYAN};
                color: {C_BLACK};
            }}
            QPushButton:pressed {{
                padding-top: 3px;
                background-color: {C_BLACK};
            }}
        """)'''
btn_back_new = '''        btn_back.setStyleSheet(f"""
            QPushButton {{
                background-color: {C_DARK_BG};
                color: {C_WHITE};
                font-size: 24px;
                font-weight: bold;
                border-radius: 10px;
                border: 2px solid {C_CYAN};
            }}
            QPushButton:hover {{
                background-color: #4a4a52;
            }}
            QPushButton:pressed {{
                padding-top: 3px;
                background-color: #1e1e22;
            }}
        """)'''
content = content.replace(btn_back_old, btn_back_new)

btn_back_old2 = '''        btn_back.setStyleSheet(f"""
            QPushButton {{
                background-color: {C_DARK_BG};
                color: {C_WHITE};
                font-size: 20px;
                font-weight: bold;
                border-radius: 10px;
                border: 2px solid {C_CYAN};
            }}
            QPushButton:hover {{
                background-color: {C_CYAN};
                color: {C_BLACK};
            }}
            QPushButton:pressed {{
                padding-top: 3px;
                background-color: {C_BLACK};
            }}
        """)'''
btn_back_new2 = '''        btn_back.setStyleSheet(f"""
            QPushButton {{
                background-color: {C_DARK_BG};
                color: {C_WHITE};
                font-size: 20px;
                font-weight: bold;
                border-radius: 10px;
                border: 2px solid {C_CYAN};
            }}
            QPushButton:hover {{
                background-color: #4a4a52;
            }}
            QPushButton:pressed {{
                padding-top: 3px;
                background-color: #1e1e22;
            }}
        """)'''
content = content.replace(btn_back_old2, btn_back_new2)

btn_back_old3 = '''        btn_back.setStyleSheet(f"""
            QPushButton {{
                background-color: {C_DARK_BG};
                color: {C_WHITE};
                font-size: 18px;
                font-weight: bold;
                border-radius: 10px;
                border: 2px solid {C_CYAN};
            }}
            QPushButton:hover {{
                background-color: {C_CYAN};
                color: {C_BLACK};
            }}
            QPushButton:pressed {{
                padding-top: 3px;
                background-color: {C_BLACK};
            }}
        """)'''
btn_back_new3 = '''        btn_back.setStyleSheet(f"""
            QPushButton {{
                background-color: {C_DARK_BG};
                color: {C_WHITE};
                font-size: 18px;
                font-weight: bold;
                border-radius: 10px;
                border: 2px solid {C_CYAN};
            }}
            QPushButton:hover {{
                background-color: #4a4a52;
            }}
            QPushButton:pressed {{
                padding-top: 3px;
                background-color: #1e1e22;
            }}
        """)'''
content = content.replace(btn_back_old3, btn_back_new3)

btn_back_old4 = '''        btn_back.setStyleSheet(f"""
            QPushButton {{
                background-color: {C_DARK_BG}; 
                color: {C_WHITE}; 
                font-size: 22px; 
                font-weight: bold; 
                border-radius: 12px;
                border: 2px solid {C_CYAN};
            }}
            QPushButton:hover {{
                background-color: {C_CYAN};
                color: {C_BLACK};
            }}
            QPushButton:pressed {{
                padding-top: 3px;
                background-color: {C_BLACK};
            }}
        """)'''
btn_back_new4 = '''        btn_back.setStyleSheet(f"""
            QPushButton {{
                background-color: {C_DARK_BG}; 
                color: {C_WHITE}; 
                font-size: 22px; 
                font-weight: bold; 
                border-radius: 12px;
                border: 2px solid {C_CYAN};
            }}
            QPushButton:hover {{
                background-color: #4a4a52;
            }}
            QPushButton:pressed {{
                padding-top: 3px;
                background-color: #1e1e22;
            }}
        """)'''
content = content.replace(btn_back_old4, btn_back_new4)

# btn_portrait
btn_portrait_old = '''        btn_portrait.setStyleSheet(f"""
            QPushButton {{
                background-color: {C_CYAN}; 
                color: {C_BLACK}; 
                font-size: 40px; 
                border-radius: 20px;
                border: 3px solid {C_WHITE};
            }}
            QPushButton:hover {{
                background-color: {C_SCARLET};
                color: {C_WHITE};
            }}
            QPushButton:pressed {{
                background-color: {C_CYAN_DARK};
                padding-top: 5px;
            }}
        """)'''
btn_portrait_new = '''        btn_portrait.setStyleSheet(f"""
            QPushButton {{
                background-color: {C_CYAN}; 
                color: {C_BLACK}; 
                font-size: 40px; 
                border-radius: 20px;
                border: 3px solid {C_WHITE};
            }}
            QPushButton:hover {{
                background-color: {C_CYAN_HOVER};
            }}
            QPushButton:pressed {{
                background-color: {C_CYAN_DARK};
                padding-top: 5px;
            }}
        """)'''
content = content.replace(btn_portrait_old, btn_portrait_new)

# btn_char
btn_char_old = '''        btn_char.setStyleSheet(f"""
            QPushButton {{
                background-color: {C_SCARLET}; 
                color: {C_WHITE}; 
                font-size: 40px; 
                border-radius: 20px;
                border: 3px solid {C_WHITE};
            }}
            QPushButton:hover {{
                background-color: {C_CYAN};
                color: {C_BLACK};
            }}
            QPushButton:pressed {{
                background-color: {C_CYAN_DARK};
                padding-top: 5px;
            }}
        """)'''
btn_char_new = '''        btn_char.setStyleSheet(f"""
            QPushButton {{
                background-color: {C_SCARLET}; 
                color: {C_WHITE}; 
                font-size: 40px; 
                border-radius: 20px;
                border: 3px solid {C_WHITE};
            }}
            QPushButton:hover {{
                background-color: {C_SCARLET_HOVER};
            }}
            QPushButton:pressed {{
                background-color: {C_SCARLET_DARK};
                padding-top: 5px;
            }}
        """)'''
content = content.replace(btn_char_old, btn_char_new)

# portrait styles
style_old = '''        for i, (name, prompt) in enumerate(self.prompts_dict.items()):
            btn = QPushButton(name.split(".")[-1].strip())
            btn.setFixedSize(200, 100)
            color = style_colors[i % len(style_colors)]
            btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: {color}; 
                    color: {C_BLACK if color == C_CYAN else C_WHITE}; 
                    font-size: 18px; 
                    font-weight: bold; 
                    border-radius: 10px;
                    border: 1px solid {C_WHITE};
                }}
                QPushButton:hover {{
                    border: 3px solid {C_WHITE};
                    background-color: {C_WHITE};
                    color: {C_BLACK};
                }}
                QPushButton:pressed {{
                    padding-top: 3px;
                    background-color: {C_DARK_BG};
                }}
            """)'''
style_new = '''        style_hover_colors = [C_CYAN_HOVER, C_SCARLET_HOVER, C_CYAN_HOVER, C_SCARLET_HOVER]
        style_dark_colors = [C_CYAN_DARK, C_SCARLET_DARK, C_CYAN_DARK, C_SCARLET_DARK]
        
        for i, (name, prompt) in enumerate(self.prompts_dict.items()):
            btn = QPushButton(name.split(".")[-1].strip())
            btn.setFixedSize(200, 100)
            color = style_colors[i % len(style_colors)]
            hov_c = style_hover_colors[i % len(style_hover_colors)]
            dark_c = style_dark_colors[i % len(style_dark_colors)]
            text_c = C_BLACK if color == C_CYAN else C_WHITE
            
            btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: {color}; 
                    color: {text_c}; 
                    font-size: 18px; 
                    font-weight: bold; 
                    border-radius: 10px;
                    border: 1px solid {C_WHITE};
                }}
                QPushButton:hover {{
                    border: 3px solid {C_WHITE};
                    background-color: {hov_c};
                }}
                QPushButton:pressed {{
                    padding-top: 3px;
                    background-color: {dark_c};
                }}
            """)'''
content = content.replace(style_old, style_new)

# char selection
char_old = '''            btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: {C_CYAN}; 
                    border-radius: 15px; 
                    border: 2px solid {C_WHITE};
                }}
                QPushButton:hover {{
                    border: 4px solid {C_SCARLET};
                    background-color: {C_WHITE};
                }}
                QPushButton:pressed {{
                    background-color: {C_CYAN_DARK};
                }}
            """)'''
char_new = '''            btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: {C_CYAN}; 
                    border-radius: 15px; 
                    border: 2px solid {C_WHITE};
                }}
                QPushButton:hover {{
                    border: 4px solid {C_WHITE};
                    background-color: {C_CYAN_HOVER};
                }}
                QPushButton:pressed {{
                    background-color: {C_CYAN_DARK};
                    padding-top: 5px;
                }}
            """)'''
content = content.replace(char_old, char_new)

# char styles
prompt_old = '''        for i, (name, prompt) in enumerate(self.char_prompts_dict.items()):
            btn = QPushButton(name)
            btn.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
            color = style_colors[i % len(style_colors)]
            btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: {color}; 
                    color: {C_BLACK if color == C_CYAN else C_WHITE}; 
                    font-size: 20px; 
                    font-weight: bold; 
                    border-radius: 12px; 
                    padding: 10px;
                    border: 1px solid {C_WHITE};
                }}
                QPushButton:hover {{
                    border: 3px solid {C_WHITE};
                    background-color: {C_WHITE};
                    color: {C_BLACK};
                }}
                QPushButton:pressed {{
                    padding-top: 3px;
                    background-color: {C_DARK_BG};
                }}
            """)'''
prompt_new = '''        style_hover_colors = [C_CYAN_HOVER, C_SCARLET_HOVER, C_CYAN_HOVER, C_SCARLET_HOVER]
        style_dark_colors = [C_CYAN_DARK, C_SCARLET_DARK, C_CYAN_DARK, C_SCARLET_DARK]
        
        for i, (name, prompt) in enumerate(self.char_prompts_dict.items()):
            btn = QPushButton(name)
            btn.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
            color = style_colors[i % len(style_colors)]
            hov_c = style_hover_colors[i % len(style_hover_colors)]
            dark_c = style_dark_colors[i % len(style_dark_colors)]
            text_c = C_BLACK if color == C_CYAN else C_WHITE
            
            btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: {color}; 
                    color: {text_c}; 
                    font-size: 20px; 
                    font-weight: bold; 
                    border-radius: 12px; 
                    padding: 10px;
                    border: 1px solid {C_WHITE};
                }}
                QPushButton:hover {{
                    border: 3px solid {C_WHITE};
                    background-color: {hov_c};
                }}
                QPushButton:pressed {{
                    padding-top: 3px;
                    background-color: {dark_c};
                }}
            """)'''
content = content.replace(prompt_old, prompt_new)

# btn_start_portrait
start_port_old = '''        self.btn_start_portrait.setStyleSheet(f"""
            QPushButton {{
                background-color: {C_SCARLET}; 
                color: {C_WHITE}; 
                font-size: 25px; 
                font-weight: bold; 
                border-radius: 10px;
            }}
            QPushButton:hover {{
                background-color: {C_CYAN};
                color: {C_BLACK};
            }}
            QPushButton:pressed {{
                background-color: {C_CYAN_DARK};
                padding-top: 5px;
            }}
            QPushButton:disabled {{
                background-color: #444;
                color: #777;
            }}
        """)'''
start_port_new = '''        self.btn_start_portrait.setStyleSheet(f"""
            QPushButton {{
                background-color: {C_SCARLET}; 
                color: {C_WHITE}; 
                font-size: 25px; 
                font-weight: bold; 
                border-radius: 10px;
            }}
            QPushButton:hover {{
                background-color: {C_SCARLET_HOVER};
            }}
            QPushButton:pressed {{
                background-color: {C_SCARLET_DARK};
                padding-top: 5px;
            }}
            QPushButton:disabled {{
                background-color: #444;
                color: #777;
            }}
        """)'''
content = content.replace(start_port_old, start_port_new)

# btn_start_char
start_char_old = '''        self.btn_start_char.setStyleSheet(f"""
            QPushButton {{
                background-color: {C_SCARLET}; 
                color: {C_WHITE}; 
                font-size: 28px; 
                font-weight: bold; 
                border-radius: 15px;
            }}
            QPushButton:hover {{
                background-color: {C_CYAN};
                color: {C_BLACK};
            }}
            QPushButton:pressed {{
                background-color: {C_CYAN_DARK};
                padding-top: 5px;
            }}
            QPushButton:disabled {{
                background-color: #444;
                color: #777;
            }}
        """)'''
start_char_new = '''        self.btn_start_char.setStyleSheet(f"""
            QPushButton {{
                background-color: {C_SCARLET}; 
                color: {C_WHITE}; 
                font-size: 28px; 
                font-weight: bold; 
                border-radius: 15px;
            }}
            QPushButton:hover {{
                background-color: {C_SCARLET_HOVER};
            }}
            QPushButton:pressed {{
                background-color: {C_SCARLET_DARK};
                padding-top: 5px;
            }}
            QPushButton:disabled {{
                background-color: #444;
                color: #777;
            }}
        """)'''
content = content.replace(start_char_old, start_char_new)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)
print("Updated successfully")