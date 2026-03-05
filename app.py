import streamlit as st
from calculator import calcular_tarifa, calcular_proyecto

st.set_page_config(page_title="Calculaadora Freelance Pro", page_icon="💼")

st.title("💼 Calculadora de Presupuesto Freelance Pro")
st.markdown("Calcula cuánto deberías cobrar como freelancer de forma profesional.")

st.sidebar.header("Configuración")

gastos = st.sidebar.number_input("Gastos mensuales", min_value=0.0)
horas_mes = st.sidebar.number_input("Horas trabajadas al mes", min_value=1.0)
margen = st.sidebar.slider("Margen de ganancia (%)", 0, 100, 30)
impuestos = st.sidebar.slider("Impuestos (%)", 0, 100, 0)
ahorro = st.sidebar.slider("Ahorro/Fondo emergencia (%)", 0, 100, 10)

if st.sidebar.button("Calcular tarifa"):

    try:
        tarifa = calcular_tarifa(
            gastos,
            horas_mes,
            margen,
            impuestos,
            ahorro
        )

        st.success(f"💰 Tarifa recomendada por hora: ${tarifa:.2f}")

        st.subheader("Calculadora por Proyecto")
        horas_proyecto = st.number_input("Horas estimadas del proyecto", min_value=1.0)

        if st.button("Calcular proyecto"):
            total = calcular_proyecto(tarifa, horas_proyecto)
            st.info(f"📦 Precio recomendado del proyecto: ${total:.2f}")

    except ValueError as e:
        st.error(str(e))
