import os
from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import (
	VisionTool
)



@CrewBase
class SistemaDeProcesamientoAutomaticoDeFacturasCrew:
    """SistemaDeProcesamientoAutomaticoDeFacturas crew"""

    
    @agent
    def especialista_en_extraccion_de_datos_ocr(self) -> Agent:
        
        return Agent(
            config=self.agents_config["especialista_en_extraccion_de_datos_ocr"],
            tools=[VisionTool()],
            reasoning=False,
            inject_date=True,
            llm=LLM(
                model="gpt-4o-mini",
                temperature=0.7,
            ),
        )
    
    @agent
    def especialista_en_validacion_y_normalizacion_de_datos(self) -> Agent:
        
        return Agent(
            config=self.agents_config["especialista_en_validacion_y_normalizacion_de_datos"],
            tools=[],
            reasoning=False,
            inject_date=True,
            llm=LLM(
                model="gpt-4o-mini",
                temperature=0.7,
            ),
        )
    
    @agent
    def administrador_de_almacenamiento_en_base_de_datos(self) -> Agent:
        
        return Agent(
            config=self.agents_config["administrador_de_almacenamiento_en_base_de_datos"],
            tools=[],
            reasoning=False,
            inject_date=True,
            llm=LLM(
                model="gpt-4o-mini",
                temperature=0.7,
            ),
        )
    
    @agent
    def analista_de_control_de_calidad_y_reportes(self) -> Agent:
        
        return Agent(
            config=self.agents_config["analista_de_control_de_calidad_y_reportes"],
            tools=[],
            reasoning=False,
            inject_date=True,
            llm=LLM(
                model="gpt-4o-mini",
                temperature=0.7,
            ),
        )
    

    
    @task
    def extraer_datos_de_facturas_desde_imagenes(self) -> Task:
        return Task(
            config=self.tasks_config["extraer_datos_de_facturas_desde_imagenes"],
        )
    
    @task
    def validar_y_normalizar_datos_de_facturas(self) -> Task:
        return Task(
            config=self.tasks_config["validar_y_normalizar_datos_de_facturas"],
        )
    
    @task
    def almacenar_datos_de_facturas_en_base_de_datos(self) -> Task:
        return Task(
            config=self.tasks_config["almacenar_datos_de_facturas_en_base_de_datos"],
        )
    
    @task
    def generar_reporte_de_calidad_del_procesamiento(self) -> Task:
        return Task(
            config=self.tasks_config["generar_reporte_de_calidad_del_procesamiento"],
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the SistemaDeProcesamientoAutomaticoDeFacturas crew"""
        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
        )
