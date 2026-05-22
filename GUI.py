from tkinter import *

class Gui():

    def __init__(self):
        self.window = Tk()
        self.window.wm_title("PYPROJ Versão 1.0")

        self.txtNome      = StringVar()
        self.txtSobrenome = StringVar()
        self.txtEmail     = StringVar()
        self.txtCPF       = StringVar()

        Label(self.window, text="Nome").grid(      row=0, column=0, sticky='E', padx=5, pady=5)
        Label(self.window, text="Sobrenome").grid( row=1, column=0, sticky='E', padx=5, pady=5)
        Label(self.window, text="E-mail").grid(    row=2, column=0, sticky='E', padx=5, pady=5)
        Label(self.window, text="CPF").grid(       row=3, column=0, sticky='E', padx=5, pady=5)

        self.entNome      = Entry(self.window, textvariable=self.txtNome,      width=30)
        self.entSobrenome = Entry(self.window, textvariable=self.txtSobrenome, width=30)
        self.entEmail     = Entry(self.window, textvariable=self.txtEmail,     width=30)
        self.entCPF       = Entry(self.window, textvariable=self.txtCPF,       width=30)

        self.entNome.grid(      row=0, column=1, padx=5, pady=5)
        self.entSobrenome.grid( row=1, column=1, padx=5, pady=5)
        self.entEmail.grid(     row=2, column=1, padx=5, pady=5)
        self.entCPF.grid(       row=3, column=1, padx=5, pady=5)

        self.listClientes  = Listbox(self.window, width=60)
        self.scrollClientes = Scrollbar(self.window)

        self.listClientes.grid(  row=0, column=2, rowspan=10, padx=10, pady=5, sticky='NS')
        self.scrollClientes.grid(row=0, column=3, rowspan=10, sticky='NS')

        self.listClientes.configure(yscrollcommand=self.scrollClientes.set)
        self.scrollClientes.configure(command=self.listClientes.yview)

        self.btnViewAll = Button(self.window, text="Ver todos")
        self.btnBuscar  = Button(self.window, text="Buscar")
        self.btnInserir = Button(self.window, text="Inserir")
        self.btnUpdate  = Button(self.window, text="Atualizar Selecionado")
        self.btnDel     = Button(self.window, text="Deletar Selecionado")
        self.btnClose   = Button(self.window, text="Fechar")

        self.btnViewAll.grid(row=4, column=0, columnspan=2, sticky='WE', padx=5, pady=3)
        self.btnBuscar.grid( row=5, column=0, columnspan=2, sticky='WE', padx=5, pady=3)
        self.btnInserir.grid(row=6, column=0, columnspan=2, sticky='WE', padx=5, pady=3)
        self.btnUpdate.grid( row=7, column=0, columnspan=2, sticky='WE', padx=5, pady=3)
        self.btnDel.grid(    row=8, column=0, columnspan=2, sticky='WE', padx=5, pady=3)
        self.btnClose.grid(  row=9, column=0, columnspan=2, sticky='WE', padx=5, pady=3)

    def run(self):
        self.window.mainloop()
