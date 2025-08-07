import customtkinter

customtkinter.set_appearance_mode("dark")

window = customtkinter.CTk()
window.geometry("500x500")

element = customtkinter.CTkLabel(window, text="conversor de moedas")
texto_moeda_origem = customtkinter.CTkLabel(window, text="selecione a moeda de origem")
texto_moeda_destino = customtkinter.CTkLabel(window, text="Selecione a moeda de destino")

campo_moeda_origem = customtkinter.CTkOptionMenu(window, values=["USD", "BRL", "EUR", "RMB"])
campo_moeda_destino = customtkinter.CTkOptionMenu(window, values=["USD", "BRL", "EUR", "RMB"])

#função converter moeda
def converter_moeda():
    print("converter moeda")

botao_converter= customtkinter.CTkButton(window, text="Converter", command=converter_moeda)

lista_moedas = customtkinter.CTkScrollableFrame(window)
#frame funciona como subjanela dentro de uma janela principal
#scrolable frame funciona como uma subjanela que funciona dentro de uma lista principal

moedas_disponoveis = ["USD: Dolar americano", "BRL: Real brasileiro", "RMB: yuan chinês", "EUR: euro"]
for moeda in moedas_disponoveis:
    texto_moeda = customtkinter.CTkLabel(lista_moedas, text=moeda)
    texto_moeda.pack()


#colocar os elementos na tela
element.pack(padx=10, pady=10)
texto_moeda_origem.pack(padx=10, pady=10)
campo_moeda_origem.pack(padx=10, pady=10)
texto_moeda_destino.pack(padx=10, pady=10)
campo_moeda_destino.pack(padx=10, pady=10)
botao_converter.pack(padx=10, pady=10)
lista_moedas.pack(padx=10, pady=10)

window.mainloop()
