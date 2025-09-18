import flet as ft
import math

def main(page: ft.Page):
    page.title = "Calculadora"
    page.bgcolor = ft.Colors.BLUE_800


    titulo = ft.Text(
        "calculadora basica",
        size=80,
        color=ft.Colors.YELLOW_100,
        text_align="center",
        weight="bold"
    )


    num1 = ft.TextField(
        label="Numero 1",
        width=200,
        text_style=ft.TextStyle(color=ft.Colors.YELLOW_100)
    )

    num2 = ft.TextField(
        label="Numero 2",
        width=200,
        text_style=ft.TextStyle(color=ft.Colors.YELLOW_100)
    )

    resultado = ft.TextField(
        value="Resultado:   ",
        size=20,
        color=ft.Colors.YELLOW_100,
        text_align="center"
    )


    info = ft.Container(
        content=ft.Text(
            "📊 Para el boton Porcentaje: el campo de arriba es el numero base y el de abajo es el porcentaje (5) que quieres calcular.",
            size=13,
            color=ft.Colors.YELLOW_100,
            text_align="center",
            italic=True,
            max_lines=2,
            overflow="clip"
        ),
        alignment=ft.alignment.center,
        width=400,
        padding=5
    )

    def mostrar_resultado(valor):
        resultado.value = f"Resultado: {valor}"
        page.update()

    def suma(e):
        try:
            res = float (num1.value) + float(num2.value)
            mostrar_resultado(res)
        except:
            mostrar_resultado("Error")
    
    def resta(e):
        try:
            res = float (num1.value) - float(num2.value)
            mostrar_resultado(res)
        except:
            mostrar_resultado("Error")

    def multiplicasion(e):
        try:
            res = float (num1.value) * float(num2.value)
            mostrar_resultado(res)
        except:
            mostrar_resultado("Error")
    
    def division(e):
        try:
            if float(num2.value) == 0:
                mostrar_resultado("divicion por 0")
            else:
                res = float(num1.value) / float(num2.value)

        except:
            mostrar_resultado("Error")
        
    def porcentaje(e):
        try:
            res = (float(num1.value) * float(num2.value)) / 100
            mostrar_resultado(res)
        except:
            mostrar_resultado("Erroe")
    
    def raiz_cuadrada(e):
        try:
            res1 = math.sqrt(float(num1.value))
            res2 = math.sqrt(float(num1.value))
            mostrar_resultado(f"✔{num1.value}={res1:.2f} ✔{num2.value}={res2:.2f}")
        except:
            mostrar_resultado("Error")
    
    page.add(
        ft.Column(
            [
                ft.Row([titulo], alignment="center"),
                ft.Row([num1], alignment="center"),
                ft.Row([num2], alignment="center"),
                ft.Row(
                    [
                        ft.ElevateButton