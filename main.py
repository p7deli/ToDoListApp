import tkinter as tk
from customtkinter import CTkEntry, CTkButton, CTkScrollableFrame, CTkFrame, CTkCheckBox, CTkLabel


WIDTH = 500
HEIGHT = 600
FRAMELIST = []
DATALIST = []
IDTODO = 1


class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.x = ((self.winfo_screenwidth() // 2) - (WIDTH//2))
        self.y = ((self.winfo_screenheight() // 2) - (HEIGHT//2)) - 20

        self.title('TODO List App')
        self.geometry(f'{WIDTH}x{HEIGHT}+{self.x}+{self.y}')
        self.resizable(False, False)

        # ----------------- ویجت ها
        tk.Label(self, text='📝 برنامه مدیریت لیست کارها 📝', font=('B Nazanin', 20)).pack(pady=5)

        self.txt_add = CTkEntry(self, width=250, height=40, font=('B Nazanin', 15, 'bold'), justify=tk.RIGHT,
                                fg_color='white', text_color='black', border_color='#d9d8d7')
        self.txt_add.pack(pady=10)

        CTkButton(self, text='افزودن', width=100, fg_color='white', border_color='#d9d8d7',
                  font=('B Nazanin', 20, 'bold'), text_color='black', hover_color='#d9d8d7',
                  border_width=2, command=self.add_todo).pack(pady=5)

        self.frame_todo = CTkScrollableFrame(self, width=WIDTH-50, height=400, fg_color='#d9d8d7',
                                             corner_radius=5, scrollbar_button_color='#4d4c4c')
        self.frame_todo.pack(pady=5)


    def reset_frame(self):
        global FRAMELIST
        for frame in FRAMELIST:
            frame.destroy()
        FRAMELIST.clear()
    
    def make_command(self, id_, checkbox, frame_):
        return lambda: self.check_click(id_, checkbox, frame_)
    
    def show_list(self):
        global DATALIST, WIDTH

        self.reset_frame()

        for item in DATALIST:
            is_checked = item[-1]
            # background = "#b4fa9b" if is_checked else "#fa8181"

            frame_ = CTkFrame(self.frame_todo, width=WIDTH-50, fg_color="#cfcfcf", height=50)
            frame_.pack(padx=5, pady=5)

            CTkButton(frame_, text='X', font=('Arial', 30, 'bold'), width=40, height=40, fg_color="#f5b3b3", hover_color="#fa6464", command=lambda id_=item[0]: self.delete_item(id_)).place(x=5, y=5)

            CTkLabel(frame_, text=item[1], text_color='black', width=340, font=('B nazanin', 20), height=40).place(x=50, y=5)

            checkbox = CTkCheckBox(frame_, text='', checkbox_width=40, checkbox_height=40,
                                   fg_color="#a6fa91", text_color='white', hover=False, border_color='white')
            checkbox.place(x=395, y=5)

            checkbox.configure(command=self.make_command(item[0], checkbox, frame_))
            checkbox.select() if is_checked else checkbox.deselect()

            FRAMELIST.append(frame_)

    def add_todo(self):
        global IDTODO, DATALIST

        text_ = self.txt_add.get()
        if text_:
            DATALIST.append([IDTODO, text_, False])
            self.txt_add.delete(0, tk.END)
            self.show_list()
            IDTODO += 1
    
    def check_click(self, id_, checkbox, frame_):
        global DATALIST

        for item in DATALIST:
            if id_ == item[0]:
                is_checkes = checkbox.get()
                item[-1] = is_checkes
                # frame_.configure(fg_color='#b4fa9b' if is_checkes else '#fa8181')
                break

    
    def delete_item(self, id_):
        global DATALIST
        DATALIST = [item for item in DATALIST if item[0] != id_]
        self.show_list()



if __name__ == '__main__':
    app = App()
    app.mainloop()