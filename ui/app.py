# Este es el archivo principal para el FRONT usando streamlit. No modificar si no es necesario, el backend esta en la carpeta "model". La conección con el BACK está en este archivo, específicamente en la función "resolver_problema" que se importa desde "model.solver". Cualquier cambio en el backend debe reflejarse aquí para mostrar los resultados correctamente. En caso de cambio y no funcionamiento, reiniciar el servidor de streamlit.
from agent.interpreter import interpretar_resultado

import streamlit as st

from model.solver import resolver_problema

# Titulos e integrantes
st.markdown(
    "<h1 style='text-align: center;'>Programación Entera Pura</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<h3 style='text-align: center;'>Proyecto Final - Grupo 1</h3>",
    unsafe_allow_html=True
)

st.markdown(
    """
    <p style='text-align: center;'>
    David Sánchez Acero - 20232020049 <br>
    Juan Camilo Carvajal Camargo - 20232020026 <br>
    Juan David Bejarano Cristancho - 20232020056 <br>
    Giovanny Esteban Moreno Rondon - 20211020063
    </p>
    """,
    unsafe_allow_html=True
)


cant_variables = st.number_input(
    "¿Cuántas variables tiene tu problema?",
    min_value=1,
    max_value=7,
    step=1
)

if cant_variables:

    variables = []

    st.write("Coeficientes de la función objetivo:")

    cols = st.columns(cant_variables)

    for i in range(cant_variables):

        with cols[i]:

            coef = st.number_input(
                label=f"x{i+1}",
                key=f"var_{i}",
                step=1,
                format="%d"
            )

            variables.append(coef)


seleccion_min_max = st.selectbox(
    "¿Quieres maximizar o minimizar?",
    ("Maximizar", "Minimizar")
)


cant_restricciones = st.number_input(
    "¿Cuántas restricciones tiene tu problema?",
    min_value=1,
    step=1,
    max_value=15
)

restricciones = []

for r in range(cant_restricciones):

    st.subheader(f"Restricción {r+1}")

    cols = st.columns(cant_variables + 2)

    coeficientes = []

    # Coeficientes
    for i in range(cant_variables):

        with cols[i]:

            coef = st.number_input(
                label=f"x{i+1}",
                key=f"r{r}_x{i}",
                step=1,
                format="%d"
            )

            coeficientes.append(coef)

    # Signo
    with cols[-2]:

        signo = st.selectbox(
            "Signo",
            ["<=", ">=", "<", ">", "="],
            key=f"signo_{r}"
        )

    # Valor a la derecha del signo (RHS)
    with cols[-1]:

        rhs = st.number_input(
            "Valor",
            key=f"rhs_{r}",
            step=1,
            format="%d"
        )

    restricciones.append({
        "coeficientes": coeficientes,
        "signo": signo,
        "rhs": rhs
    })


st.markdown(
    "<h2 style='text-align: center;'>Modelo Matemático</h2>",
    unsafe_allow_html=True
)


funcion_objetivo = ""

for i, coef in enumerate(variables):

    if coef == int(coef):
        coef = int(coef)

    funcion_objetivo += f"{coef}x_{i+1}"

    if i < len(variables) - 1:
        funcion_objetivo += " + "

tipo = "MAX" if seleccion_min_max == "Maximizar" else "MIN"

st.latex(
    rf"{tipo} \quad Z = {funcion_objetivo}"
)



st.markdown(
    "<h3 style='text-align: center;'>Sujeto a:</h3>",
    unsafe_allow_html=True
)

for r in restricciones:

    expresion = ""

    for i, coef in enumerate(r["coeficientes"]):

        # Quitar decimales en la muestra final
        if coef == int(coef):
            coef = int(coef)

        expresion += f"{coef}x_{i+1}"

        if i < len(r["coeficientes"]) - 1:
            expresion += " + "


    signo = r["signo"]

    if signo == "<=":
        signo = r"\leq"

    elif signo == ">=":
        signo = r"\geq"

    # RHS sin decimales
    rhs = r["rhs"]

    if rhs == int(rhs):
        rhs = int(rhs)

    expresion += f" {signo} {rhs}"

    st.latex(expresion)


restriccion_no_negatividad = ""

for i in range(len(variables)):

    restriccion_no_negatividad += f"x_{i+1}"

    if i < len(variables) - 1:
        restriccion_no_negatividad += ", "

restriccion_no_negatividad += r" \geq 0"

st.latex(restriccion_no_negatividad)

# Variables enteras
restriccion_enteras = ""

for i in range(len(variables)):

    restriccion_enteras += f"x_{i+1}"

    if i < len(variables) - 1:
        restriccion_enteras += ", "

restriccion_enteras += r" \in \mathbb{Z}"

st.latex(restriccion_enteras)





# CONECCIÓN CON EL BACKEND!!!!!!!!!!!!!!!! juancamiloesgei





if st.button("Resolver problema", use_container_width=True):

    resultado = resolver_problema(
        tipo=tipo,
        objetivo=variables,
        restricciones=restricciones
    )

    st.divider()

    st.markdown(
        "<h1 style='text-align:center;'>Resultados</h1>",
        unsafe_allow_html=True
    )

    estado = resultado["estado"]


    if estado == "Optimal":

        st.success("Se encontró una solución óptima")

        col1, col2 = st.columns(2)

        with col1:

            st.markdown(
                "### Variables de decisión"
            )

            for variable, valor in resultado["solucion"].items():

                st.latex(
                    rf"{variable} = {valor}"
                )

        with col2:

            st.markdown(
                "### Valor óptimo"
            )

            st.latex(
                rf"Z = {resultado['valor_objetivo']}"
            )

        st.divider()


        st.markdown(
            "<h3 style='text-align:center;'>Información del Solver</h3>",
            unsafe_allow_html=True
        )

        info1, info2, info3 = st.columns(3)

        with info1:

            st.metric(
                "Tiempo ejecución",
                f"{resultado['tiempo']} s"
            )

        with info2:

            st.metric(
                "Variables",
                resultado["cantidad_variables"]
            )

        with info3:

            st.metric(
                "Restricciones",
                resultado["cantidad_restricciones"]
            )

        st.info(
            "Método utilizado: Branch and Bound "
            "mediante CBC Solver."
        )

        st.divider()

        st.markdown(
            "<h2 style='text-align:center;'>Análisis del Agente IA</h2>",
            unsafe_allow_html=True
        )

        with st.spinner("El agente IA está analizando la solución..."):

            analisis = interpretar_resultado(
                tipo,
                variables,
                restricciones,
                resultado
            )

        st.write(analisis)


    elif estado == "Infeasible":

        st.error(
            "El problema no tiene solución factible."
        )

        st.warning(
            "Las restricciones son incompatibles "
            "entre sí."
        )


    elif estado == "Unbounded":

        st.error(
            "El problema no está acotado."
        )

        st.warning(
            "La función objetivo puede crecer "
            "indefinidamente."
        )


    else:

        st.error(
            f"No se pudo resolver el problema.\n\n"
            f"Estado del solver: {estado}"
        )

