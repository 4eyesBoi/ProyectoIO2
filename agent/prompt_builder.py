def construir_prompt(tipo, objetivo, restricciones, resultado):

    texto_objetivo = ""

    for i, coef in enumerate(objetivo):

        texto_objetivo += f"{coef}x{i+1}"

        if i < len(objetivo) - 1:
            texto_objetivo += " + "


    texto_restricciones = ""

    for r in restricciones:

        restriccion = ""

        for i, coef in enumerate(r["coeficientes"]):

            restriccion += f"{coef}x{i+1}"

            if i < len(r["coeficientes"]) - 1:
                restriccion += " + "

        restriccion += f" {r['signo']} {r['rhs']}"

        texto_restricciones += restriccion + "\n"


    texto_solucion = ""

    for variable, valor in resultado["solucion"].items():

        texto_solucion += f"{variable} = {valor}\n"


    prompt = f"""
Eres un experto en Investigación de Operaciones y Programación Entera Pura.

Analiza el siguiente problema:

Función objetivo:
{tipo} Z = {texto_objetivo}

Restricciones:
{texto_restricciones}

Resultado óptimo encontrado:
{texto_solucion}

Valor óptimo:
Z = {resultado["valor_objetivo"]}

Explica:
1. Qué decisión tomó el modelo
2. Qué significa la solución
3. Qué restricciones parecen importantes
4. Posibles interpretaciones o mejoras

Responde de forma clara y profesional.
"""

    return prompt