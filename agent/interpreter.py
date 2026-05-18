from .prompt_builder import construir_prompt
from .llm_client import consultar_modelo


def interpretar_resultado(tipo, objetivo, restricciones, resultado):

    prompt = construir_prompt(
        tipo,
        objetivo,
        restricciones,
        resultado
    )

    respuesta = consultar_modelo(prompt)

    return respuesta