from pulp import *
import time

def resolver_problema(tipo, objetivo, restricciones):

    modelo = LpProblem(
        "Programacion_Entera_Pura",
        LpMaximize if tipo == "MAX" else LpMinimize
    )

    variables = []

    for i in range(len(objetivo)):

        variable = LpVariable(
            name=f"x{i+1}",
            lowBound=0,
            cat="Integer"
        )

        variables.append(variable)


    modelo += lpSum(
        objetivo[i] * variables[i]
        for i in range(len(objetivo))
    )


    for r in restricciones:

        expresion = lpSum(
            r["coeficientes"][i] * variables[i]
            for i in range(len(objetivo))
        )

        if r["signo"] == "<=" or r["signo"] == "<":

            modelo += expresion <= r["rhs"]

        elif r["signo"] == ">=" or r["signo"] == ">":

            modelo += expresion >= r["rhs"]

        elif r["signo"] == "=":

            modelo += expresion == r["rhs"]


    inicio = time.time()
    estado = modelo.solve(PULP_CBC_CMD(msg=False))
    fin = time.time()

    resultado = {
        "estado": LpStatus[estado]
    }


    resultado["tiempo"] = round(fin - inicio, 5)

    resultado["solver"] = "CBC Solver"

    resultado["cantidad_variables"] = len(objetivo)

    resultado["cantidad_restricciones"] = len(restricciones)

    if LpStatus[estado] != "Optimal":

        return resultado
    
    
    solucion = {}

    for v in variables:

        solucion[v.name] = round(v.varValue, 4)

    resultado["solucion"] = solucion

    resultado["valor_objetivo"] = round(value(modelo.objective), 4)

    return resultado



#modelo.writeLP("modelo.lp")