import json
import shutil
import os
import re

def build_voley_babys_macro():
    # Let's define the 26 weeks structure based on EMF analysis
    weeks_data = []
    
    # Months mapping
    # Weeks 1-4: Marzo
    # Weeks 5-8: Abril
    # Weeks 9-13: Mayo
    # Weeks 14-17: Junio
    # Weeks 18-21: Julio
    # Weeks 22-26: Agosto
    
    # Dates list
    dates = [
        "1 - 7", "8 - 14", "15 - 21", "22 - 28", # Marzo (1-4)
        "29 - 4", "5 - 11", "12 - 18", "19 - 25", # Abril (5-8)
        "26 - 2", "3 - 9", "10 - 16", "17 - 23", "24 - 30", # Mayo (9-13)
        "31 - 6", "7 - 13", "14 - 20", "21 - 27", # Junio (14-17)
        "28 - 4", "5 - 11", "12 - 18", "19 - 25", # Julio (18-21)
        "26 - 1", "2 - 8", "9 - 15", "16 - 22", "23 - 29" # Agosto (22-26)
    ]
    
    # Mesociclos mapping
    # 1-4: ENTRANTE
    # 5-11: DESARROLLADOR
    # 12-16: ESTABILIZADOR
    # 17-20: CONTROL
    # 21-26: PRECOMPETITIVO
    
    # Microcycle types
    # standard sequence: O, O, O, R, O, O, O, R...
    # for last 6 weeks: O, R, A, O, A, R (extracted from EMF)
    micro_types = [
        "O", "O", "O", "R", # 1-4 (Entrante)
        "O", "O", "O", "R", "O", "O", "R", # 5-11 (Desarrollador)
        "O", "O", "O", "R", "R", # 12-16 (Estabilizador)
        "O", "O", "O", "R", # 17-20 (Control)
        "O", "R", "A", "O", "A", "R" # 21-26 (Precompetitivo)
    ]
    
    # Times (minutes) per week from EMF
    times = [
        366, 366, 366, 366, # Entrante
        630, 630, 630, 630, 630, 630, 630, # Desarrollador
        414, 414, 414, 414, 414, # Estabilizador
        144, 144, 144, 144, # Control
        189, 189, 189, 189, 189, 189 # Precompetitivo
    ]
    
    # Dosage percentages from EMF: (Física, Técnica, Táctica, Psicológica, Teórica)
    # Entrante: Physical=70% (Motrices 50% + Físicas 20%), Technical=20%, Tactical=10%, Psico/Teorica = 0%
    # Desarrollador: Physical=66.6% (Motrices 50% + Físicas 16.6%), Technical=16.6%, Tactical=16.6%
    # Estabilizador: Physical=76% (Motrices 50% + Físicas 26%), Technical=16.6% (Wait, 50% + 26% + 16.6% + 16.6% is > 100%, let's normalize)
    # Let's define clean percentage distributions:
    dosages = {
        "ENTRANTE": {
            "fisica": {"percent": 0.70, "minutos": 0},
            "tecnica": {"percent": 0.20, "minutos": 0},
            "tactica": {"percent": 0.10, "minutos": 0},
            "psicologica": {"percent": 0.0, "minutos": 0},
            "teorica": {"percent": 0.0, "minutos": 0}
        },
        "DESARROLLADOR": {
            "fisica": {"percent": 0.66, "minutos": 0},
            "tecnica": {"percent": 0.17, "minutos": 0},
            "tactica": {"percent": 0.17, "minutos": 0},
            "psicologica": {"percent": 0.0, "minutos": 0},
            "teorica": {"percent": 0.0, "minutos": 0}
        },
        "ESTABILIZADOR": {
            "fisica": {"percent": 0.60, "minutos": 0},
            "tecnica": {"percent": 0.20, "minutos": 0},
            "tactica": {"percent": 0.20, "minutos": 0},
            "psicologica": {"percent": 0.0, "minutos": 0},
            "teorica": {"percent": 0.0, "minutos": 0}
        },
        "CONTROL": {
            "fisica": {"percent": 0.50, "minutos": 0},
            "tecnica": {"percent": 0.25, "minutos": 0},
            "tactica": {"percent": 0.25, "minutos": 0},
            "psicologica": {"percent": 0.0, "minutos": 0},
            "teorica": {"percent": 0.0, "minutos": 0}
        },
        "PRECOMPETITIVO": {
            "fisica": {"percent": 0.36, "minutos": 0},
            "tecnica": {"percent": 0.24, "minutos": 0},
            "tactica": {"percent": 0.40, "minutos": 0},
            "psicologica": {"percent": 0.0, "minutos": 0},
            "teorica": {"percent": 0.0, "minutos": 0}
        }
    }
    
    # Detail breakdowns for mesocicloDetalle
    meso_details = {
        "ENTRANTE": {
            "fisica": {
                "coordinacion": {"percent": 0.50, "minutos": 0},
                "lateralidad": {"percent": 0.25, "minutos": 0},
                "equilibrio": {"percent": 0.25, "minutos": 0}
            },
            "tecnica": {
                "boleo": {"percent": 0.50, "minutos": 0},
                "antebrazo": {"percent": 0.50, "minutos": 0}
            },
            "tactica": {
                "nocion_campo": {"percent": 1.0, "minutos": 0}
            }
        },
        "DESARROLLADOR": {
            "fisica": {
                "fuerza_tren_inferior": {"percent": 0.40, "minutos": 0},
                "velocidad": {"percent": 0.30, "minutos": 0},
                "resistencia": {"percent": 0.30, "minutos": 0}
            },
            "tecnica": {
                "boleo": {"percent": 0.40, "minutos": 0},
                "antebrazo": {"percent": 0.30, "minutos": 0},
                "saque_bajo": {"percent": 0.30, "minutos": 0}
            },
            "tactica": {
                "espera": {"percent": 0.50, "minutos": 0},
                "direccionamiento": {"percent": 0.50, "minutos": 0}
            }
        },
        "ESTABILIZADOR": {
            "fisica": {
                "coordinacion_variable": {"percent": 0.40, "minutos": 0},
                "fluidez": {"percent": 0.30, "minutos": 0},
                "equilibrio_dinamico": {"percent": 0.30, "minutos": 0}
            },
            "tecnica": {
                "dedos_real": {"percent": 0.40, "minutos": 0},
                "antebrazo": {"percent": 0.30, "minutos": 0},
                "saque_bajo": {"percent": 0.30, "minutos": 0}
            },
            "tactica": {
                "tres_toques": {"percent": 0.50, "minutos": 0},
                "cobertura": {"percent": 0.50, "minutos": 0}
            }
        },
        "CONTROL": {
            "fisica": {
                "coordinacion": {"percent": 0.50, "minutos": 0},
                "resistencia": {"percent": 0.50, "minutos": 0}
            },
            "tecnica": {
                "boleo": {"percent": 0.40, "minutos": 0},
                "recepcion": {"percent": 0.30, "minutos": 0},
                "saque_bajo": {"percent": 0.30, "minutos": 0}
            },
            "tactica": {
                "control": {"percent": 0.50, "minutos": 0},
                "juego": {"percent": 0.50, "minutos": 0}
            }
        },
        "PRECOMPETITIVO": {
            "fisica": {
                "postura": {"percent": 0.50, "minutos": 0},
                "neuromuscular": {"percent": 0.50, "minutos": 0}
            },
            "tecnica": {
                "boleo": {"percent": 0.50, "minutos": 0},
                "antebrazo": {"percent": 0.50, "minutos": 0}
            },
            "tactica": {
                "tres_toques": {"percent": 0.50, "minutos": 0},
                "saque_zona": {"percent": 0.50, "minutos": 0}
            }
        }
    }
    
    # Detailed sessions for Weeks 1-4 (extracted from Tables 1 to 12)
    # Week 1 sessions
    w1_sessions = [
        {
            "id": "sesion-1-1",
            "nombre": "Sesión 1: Desarrollo de las Capacidades Motrices",
            "objetivo": "Desarrollar la coordinación motriz y la capacidad de reacción en niños a través de juegos lúdicos que integren ojo y mano, control corporal y respuesta a estímulos.",
            "materiales": "Globos inflados, música animada, bocina, aros de colores, silbato, conos",
            "procedimientos": "Parejas, círculo, grupo completo disperso",
            "metodo": "Educativo. Enseñanza por descubrimiento",
            "dosificacion": "Tiempo: 50 min. totales · Series y repeticiones indicadas por actividad",
            "actividades": [
                {
                    "id": "act-1-1-1",
                    "nombre": "Lanzar y atrapar con globos",
                    "capacidad": "Coordinación óculo-manual",
                    "descripcion": "En parejas, los niños lanzan y atrapan un globo sin dejar que caiga al suelo. Comienzan con dos manos, luego una sola. Variante: lanzar hacia arriba y palmear antes de atrapar.",
                    "dosificacion": "Duración: 20 min. · 3 series",
                    "video": "https://youtu.be/FYV_6CbuI2s"
                },
                {
                    "id": "act-1-1-2",
                    "nombre": "Danza de segmentos",
                    "capacidad": "Coordinación segmentaria",
                    "descripcion": "El entrenador nombra una parte del cuerpo y los niños la mueven al ritmo de la música. Se van combinando dos segmentos simultáneamente.",
                    "dosificacion": "Duración: 15 min. · 2 rondas",
                    "video": ""
                },
                {
                    "id": "act-1-1-3",
                    "nombre": "Toca el color cuando suene el silbato",
                    "capacidad": "Reacción compleja",
                    "descripcion": "Aros de colores en el piso. El entrenador dice un color y sopla el silbato: los niños corren al aro de ese color. Se varían la velocidad y la secuencia de colores.",
                    "dosificacion": "Duración: 15 min. · 10 repeticiones por ronda · 2 rondas",
                    "video": "https://youtube.com/shorts/DhujinpiKpM"
                }
            ]
        },
        {
            "id": "sesion-1-2",
            "nombre": "Sesión 2: Desarrollo de las Capacidades Físicas",
            "objetivo": "Desarrollar la resistencia muscular aeróbica, la fuerza y la velocidad básica mediante circuitos lúdicos y desplazamientos dinámicos.",
            "materiales": "Conos de colores, aros, línea de salida marcada",
            "procedimientos": "Circuito oval, fila por turnos, 2 carriles paralelos",
            "metodo": "Entrenamiento, Repetición",
            "dosificacion": "Tiempo total: 50 min. Intensidad baja-media progresiva",
            "actividades": [
                {
                    "id": "act-1-2-1",
                    "nombre": "Caminata animada con cambios de ritmo",
                    "capacidad": "Resistencia progresiva",
                    "descripcion": "Circuito de conos de colores: cono rojo trote, cono azul caminata, cono amarillo 5 saltos en el lugar. Se realizan 3 vueltas completas.",
                    "dosificacion": "Duración: 20 min. · 3 vueltas al circuito",
                    "video": "https://youtube.com/shorts/Ef_KXmGLWo4?si=wlyUY6qJ7mtrf8uY"
                },
                {
                    "id": "act-1-2-2",
                    "nombre": "Saltos en aros",
                    "capacidad": "Fuerza del tren inferior",
                    "descripcion": "Aros en línea. Los niños saltan de aro en aro con ambos pies, luego pie derecho, luego pie izquierdo. Final: saltar al aro más lejano posible.",
                    "dosificacion": "Duración: 15 min. · 4 series · 3 repeticiones c/u",
                    "video": "https://youtube.com/shorts/ZN2zZ96jurY"
                },
                {
                    "id": "act-1-2-3",
                    "nombre": "Carrera del ratón",
                    "capacidad": "Velocidad",
                    "descripcion": "Carrera de 10 m desde parado. Variantes: desde pie, sentado, de espaldas a la meta.",
                    "dosificacion": "Duración: 15 min. · 3 series · 3 repeticiones · 30 s descanso",
                    "video": ""
                }
            ]
        },
        {
            "id": "sesion-1-3",
            "nombre": "Sesión 3: Desarrollo de las Capacidades Técnicas",
            "objetivo": "Introducir el control de balón, el golpe de antebrazos y el saque de abajo de forma adaptada y guiada.",
            "materiales": "Globos, balones de esponja, balón de mini-voleibol, cinta de marcación",
            "procedimientos": "Espacio individual, semicírculo, fila",
            "metodo": "Enseñanza Demostrativo y corrección",
            "dosificacion": "Tiempo total: 55 min. · Énfasis en gesto técnico correcto",
            "actividades": [
                {
                    "id": "act-1-3-1",
                    "nombre": "Mi globo no cae",
                    "capacidad": "Control del balón",
                    "descripcion": "Cada niño mantiene un globo en el aire golpeándolo con las dos manos abiertas. Variante: solo mano derecha, luego izquierda, luego antebrazo.",
                    "dosificacion": "Duración: 20 min. · Meta: 10 toques consecutivos",
                    "video": "https://youtu.be/FYV_6CbuI2s"
                },
                {
                    "id": "act-1-3-2",
                    "nombre": "Antebrazos (Postura y Familiarización)",
                    "capacidad": "Direccionamiento con antebrazo",
                    "descripcion": "El entrenador demuestra postura: pies separados, rodillas flexionadas, brazos juntos y extendidos. Niños imitan sin balón (foto fija). Luego el entrenador lanza suave y ellos dirigen con el antebrazo.",
                    "dosificacion": "Duración: 20 min. · 3 series de 5 contactos",
                    "video": "https://studio.youtube.com/video/0TMFOkRvbV8/edit"
                },
                {
                    "id": "act-1-3-3",
                    "nombre": "El saque Bajo",
                    "capacidad": "Saque por abajo",
                    "descripcion": "El niño sotiene el balón con la mano no dominante a la cintura y golpea con puño cerrado de la mano dominante. Primero sin desplazamiento, luego avanzando dos pasos.",
                    "dosificacion": "Duración: 15 min. · 4 series · 5 intentos",
                    "video": "https://studio.youtube.com/video/0TMFOkRvbV8/edit"
                }
            ]
        }
    ]
    
    # Week 2 sessions
    w2_sessions = [
        {
            "id": "sesion-2-1",
            "nombre": "Sesión 1: Desarrollo de las Capacidades Motrices",
            "objetivo": "Mejorar la coordinación motriz integral mediante lanzamientos de precisión y secuencias rítmicas de movimiento.",
            "materiales": "Pelotas de esponja, aros colgados o círculos en pared, cartulinas (rojo, verde, amarillo)",
            "procedimientos": "Fila por diana, fila en avance, grupo completo",
            "metodo": "Educativo Reacción condicionada",
            "dosificacion": "Tiempo total: 50 min.",
            "actividades": [
                {
                    "id": "act-2-1-1",
                    "nombre": "Tiro al blanco con pelotas",
                    "capacidad": "Coordinación óculo-manual",
                    "descripcion": "Lanzamiento de pelotas de esponja a diana en pared o aro sostenido. Distancia inicial 2 m; si aciertan 3/5 retroceden 0,5 m. Mano dominante y no dominante.",
                    "dosificacion": "Duración: 20 min. · 5 intentos por turno · 3 rondas",
                    "video": "https://studio.youtube.com/video/xZF4Qap4oro/edit"
                },
                {
                    "id": "act-2-1-2",
                    "nombre": "El robot articulado",
                    "capacidad": "Coordinación segmentaria",
                    "descripcion": "Caminar levantando rodillas moviendo el brazo contrario (brazo der.-rodilla izq.). Agregar movimiento de cabeza al ritmo. Primero lento, luego con música.",
                    "dosificacion": "Duración: 15 min. · Recorrido de 15 m · 4 repeticiones",
                    "video": "https://studio.youtube.com/video/xZF4Qap4oro/edit"
                },
                {
                    "id": "act-2-1-3",
                    "nombre": "Semáforo de reacciones",
                    "capacidad": "Reacción compleja",
                    "descripcion": "Verde: saltar. Amarillo: girar 360°. Rojo: posición de espera. Combinaciones: verde+rojo. El entrenador alterna cartulinas con velocidad progresiva.",
                    "dosificacion": "Duración: 15 min. · 20 señales por ronda · 2 rondas",
                    "video": "https://youtube.com/shorts/Ef_KXmGLWo4?si=wlyUY6qJ7mtrf8uY"
                }
            ]
        },
        {
            "id": "sesion-2-2",
            "nombre": "Sesión 2: Desarrollo de las Capacidades Físicas",
            "objetivo": "Desarrollar la fuerza y la velocidad en la toma de posesiones básicas mediante juegos de persecución y relevos.",
            "materiales": "Conos de colores, fichas o pañuelos",
            "procedimientos": "Grupos de 4-5 por estación, 2 en competencia",
            "metodo": "Entrenamiento Circuito explicativo demostrativo",
            "dosificacion": "Tiempo total: 55 min. · Intensidad media progresiva",
            "actividades": [
                {
                    "id": "act-2-2-1",
                    "nombre": "Circuito de trabajo continuo",
                    "capacidad": "Resistencia progresiva",
                    "descripcion": "4 estaciones de 3 min: 1) Trote alrededor de conos. 2) Saltos en el lugar. 3) Desplazamiento lateral. 4) Marcha elevando rodillas. 30 s de descanso entre estaciones.",
                    "dosificacion": "Duración: 25 min. · 2 rondas completas",
                    "video": "https://youtube.com/shorts/Ef_KXmGLWo4?si=wlyUY6qJ7mtrf8uY"
                },
                {
                    "id": "act-2-2-2",
                    "nombre": "Squat con aplausos",
                    "capacidad": "Fuerza del tren inferior",
                    "descripcion": "Sentadillas con los pies al ancho de hombros: bajar en 2 tiempos, al subir aplauden. Variante final: sentadilla con salto.",
                    "dosificacion": "Duración: 15 min. · 3 series · 8 repeticiones",
                    "video": "https://youtube.com/shorts/4NAeYqgTey4?feature=share"
                },
                {
                    "id": "act-2-2-3",
                    "nombre": "Carrera del cartero",
                    "capacidad": "Velocidad",
                    "descripcion": "Salir de la base, recoger ficha de un cono (5 m), regresar, ir por otra ficha en otra dirección. Competencia de velocidad sin tirar conos.",
                    "dosificacion": "Duración: 15 min. · 2 niños por turno · 4 repeticiones",
                    "video": ""
                }
            ]
        },
        {
            "id": "sesion-2-3",
            "nombre": "Sesión 3: Desarrollo de las Capacidades Técnicas",
            "objetivo": "Reforzar el control de balón contra la pared y el golpe de antebrazos cooperativo.",
            "materiales": "Balones de esponja, pared libre, balón mini-voleibol, cuerda o red baja",
            "procedimientos": "Individual en pared, parejas enfrentadas, fila lateral",
            "metodo": "Enseñanza Corrección",
            "dosificacion": "Tiempo total: 60 min.",
            "actividades": [
                {
                    "id": "act-2-3-1",
                    "nombre": "Contra la pared",
                    "capacidad": "Control del balón",
                    "descripcion": "Golpear el balón con dos manos abiertas desde abajo contra la pared. Objetivo: que el balón rebote siempre en la misma zona.",
                    "dosificacion": "Duración: 20 min. · Series de 10 toques continuos",
                    "video": "https://youtube.com/shorts/2xn-QuVYTpA?feature=share"
                },
                {
                    "id": "act-2-3-2",
                    "nombre": "Antebrazo en parejas",
                    "capacidad": "Direccionamiento con antebrazo",
                    "descripcion": "A 2 m de distancia: un niño lanza suave y el otro recibe con antebrazo hacia arriba. Contar pases seguidos. Meta: 5 pases sin que caiga.",
                    "dosificacion": "Duración: 20 min. · 3 series · Meta 5 pases seguidos",
                    "video": "https://youtu.be/p_J94bbWtDg"
                },
                {
                    "id": "act-2-3-3",
                    "nombre": "Saque a la zona",
                    "capacidad": "Saque por abajo",
                    "descripcion": "Cuerda a 1,5 m de altura. Saque desde 3 m intentando pasar por encima. Si pasan los 5, avanzan 0,5 m.",
                    "dosificacion": "Duración: 20 min. · 3 series · 5 intentos c/u",
                    "video": ""
                }
            ]
        }
    ]
    
    # Week 3 sessions
    w3_sessions = [
        {
            "id": "sesion-3-1",
            "nombre": "Sesión 1: Desarrollo de las Capacidades Motrices",
            "objetivo": "Desarrollar la coordinación segmentaria y la reacción compleja coordinando el cuerpo con estímulos visuales y auditivos.",
            "materiales": "Pelotas de tenis, aros, música, silbato",
            "procedimientos": "Individual, grupos de 5 en fila, grupo completo",
            "metodo": "Educativo / Secuencia progresiva",
            "dosificacion": "Tiempo total: 50 min.",
            "actividades": [
                {
                    "id": "act-3-1-1",
                    "nombre": "Malabares con pelota y aro",
                    "capacidad": "Coordinación óculo-manual",
                    "descripcion": "Lanzar pelota de tenis al aire pasándola por el aro sostenido en la otra mano. Aro quieto primero, luego moviéndolo.",
                    "dosificacion": "Duración: 20 min. · 3 series · 10 intentos",
                    "video": "https://studio.youtube.com/video/xZF4Qap4oro/edit"
                },
                {
                    "id": "act-3-1-2",
                    "nombre": "Tobogán de movimientos",
                    "capacidad": "Coordinación segmentaria",
                    "descripcion": "Secuencia: 1) Paso der+brazo izq. arriba. 2) Paso izq.+brazo der. adelante. 3) Giro+palmas. 4) Salto+brazos al frente. Loop al ritmo de la música.",
                    "dosificacion": "Duración: 15 min. · Loop continuo · 5 repeticiones completas",
                    "video": ""
                },
                {
                    "id": "act-3-1-3",
                    "nombre": "Doble señal, doble acción",
                    "capacidad": "Reacción compleja",
                    "descripcion": "Palmada avanzar. Silbato retroceder. Palmada+silbato saltar en el lugar. El entrenador varía frecuencia y combinaciones.",
                    "dosificacion": "Duración: 15 min. · 20 señales por ronda · 2 rondas",
                    "video": "https://youtube.com/shorts/A8z_SkfBslo"
                }
            ]
        },
        {
            "id": "sesion-3-2",
            "nombre": "Sesión 2: Desarrollo de las Capacidades Físicas",
            "objetivo": "Incrementar la capacidad aeróbica general y la potencia explosiva del tren inferior mediante dinámicas de circuito.",
            "materiales": "Espacio amplio, escalera de agilidad o aros, conos, testigo (pañuelo)",
            "procedimientos": "Grupo completo, fila por turno, 2 equipos",
            "metodo": "Entrenamiento competitivo",
            "dosificacion": "Tiempo total: 60 min. · Intensidad media-alta",
            "actividades": [
                {
                    "id": "act-3-2-1",
                    "nombre": "Trote Narrativo",
                    "capacidad": "Resistencia progresiva",
                    "descripcion": "El entrenador narra: van por el bosque (trote suave), llega el lobo (acelerar), cruzamos el río (saltos), descansamos en la roca (marcha). 20 min. de movimiento continuo.",
                    "dosificacion": "Duración: 25 min. · Intensidad narrativa · 1 vuelta continua",
                    "video": "https://youtube.com/shorts/Ef_KXmGLWo4?si=wlyUY6qJ7mtrf8uY"
                },
                {
                    "id": "act-3-2-2",
                    "nombre": "Agilidad con saltos",
                    "capacidad": "Fuerza del tren inferior",
                    "descripcion": "Pies juntos por cuadro, un pie por cuadro, lateral. Al final: salto a aro marcado con aterrizaje controlado.",
                    "dosificacion": "Duración: 20 min. · 4 repeticiones completas",
                    "video": "https://youtube.com/shorts/ZN2zZ96jurY"
                },
                {
                    "id": "act-3-2-3",
                    "nombre": "Relevos de velocidad",
                    "capacidad": "Velocidad",
                    "descripcion": "Equipos de 4. Relevos de ida y vuelta en 15 m pasando testigo. 3 rondas. Variante: salir de cuclillas o de espaldas.",
                    "dosificacion": "Duración: 15 min. · 3 rondas · Descanso 45 s entre rondas",
                    "video": "https://youtube.com/shorts/vNh6aNsafn4?si=-vmUlwZFf_eRI1j0"
                }
            ]
        },
        {
            "id": "sesion-3-3",
            "nombre": "Sesión 3: Desarrollo de las Capacidades Técnicas",
            "objetivo": "Desarrollar el control de balón en movimiento y el pase de antebrazos desplazado hacia el objetivo.",
            "materiales": "Globos, balones de esponja, conos, red mini-voleibol o cuerda a 2 m",
            "procedimientos": "Fila en extremo, individual frente al entrenador, fila lateral",
            "metodo": "Enseñanza Demostrativo y explicativo",
            "dosificacion": "Tiempo total: 60 min.",
            "actividades": [
                {
                    "id": "act-3-3-1",
                    "nombre": "Control en movimiento",
                    "capacidad": "Control del balón",
                    "descripcion": "Desplazarse caminando mientras golpean el balón hacia arriba con las dos manos. Cruzar de un extremo al otro sin que caiga. Variante: lateral o de espaldas.",
                    "dosificacion": "Duración: 20 min. · 3 travesías · Contar toques",
                    "video": "https://youtu.be/UYYDaTw8D0o"
                },
                {
                    "id": "act-3-3-2",
                    "nombre": "Antebrazo con desplazamiento",
                    "capacidad": "Direccionamiento con antebrazo",
                    "descripcion": "El entrenador lanza el balón a distintas posiciones. El niño se desplaza, frena, se posiciona y dirige con antebrazo hacia arriba.",
                    "dosificacion": "Duración: 20 min. · 3 series · 5 intentos",
                    "video": "https://youtu.be/UYYDaTw8D0o"
                },
                {
                    "id": "act-3-3-3",
                    "nombre": "Saque con red real",
                    "capacidad": "Saque por abajo",
                    "descripcion": "Desde línea de 4 m el niño saca intentando pasar la red. Si pasa 4/5, retrocede 50 cm. Corrección de punto de contacto y apertura de cadera.",
                    "dosificacion": "Duración: 20 min. · 4 series · 5 saques",
                    "video": ""
                }
            ]
        }
    ]
    
    # Week 4 sessions
    w4_sessions = [
        {
            "id": "sesion-4-1",
            "nombre": "Sesión 1: Desarrollo de las Capacidades Motrices",
            "objetivo": "Fortalecer las capacidades coordinativas complejas introduciendo decisiones tácticas rápidas bajo estímulos variables.",
            "materiales": "Pelotas de tenis o ping-pong, conos de colores, silbato, balón",
            "procedimientos": "Parejas en movimiento, circuito de estaciones, individual",
            "metodo": "Educativo Toma de decisión bajo presión",
            "dosificacion": "Tiempo total: 50 min.",
            "actividades": [
                {
                    "id": "act-4-1-1",
                    "nombre": "Pases en movimiento con pelota pequeña",
                    "capacidad": "Coordinación óculo-manual",
                    "descripcion": "En parejas, lanzarse pelota de tenis mientras ambos caminan en la misma dirección. Variantes: rebote en suelo, lanzar sobre la cabeza.",
                    "dosificacion": "Duración: 20 min. · 3 series · 10 pases",
                    "video": "https://youtu.be/p_J94bbWtDg"
                },
                {
                    "id": "act-4-1-2",
                    "nombre": "Secuencia de circuito dinámico",
                    "capacidad": "Coordinación segmentaria",
                    "descripcion": "Circuito: 1) Brazos en círculos trotando. 2) Rodillas altas tocando palmas. 3) Giro de torso caminando. 4) Posición de voleibol + brazo de saque.",
                    "dosificacion": "Duración: 15 min. · 3 vueltas · 45 s por estación",
                    "video": "https://youtube.com/shorts/XcDhlfaw9F0"
                },
                {
                    "id": "act-4-1-3",
                    "nombre": "Reacción con decisión táctica",
                    "capacidad": "Reacción compleja",
                    "descripcion": "Al silbatazo el niño sale corriendo; el entrenador señala un cono de color al mismo tiempo. Variante: si muestra pelota cono rojo; si no cono azul.",
                    "dosificacion": "Duración: 15 min. · 5 intentos individuales · 2 rondas",
                    "video": "https://youtube.com/shorts/A8z_SkfBslo"
                }
            ]
        },
        {
            "id": "sesion-4-2",
            "nombre": "Sesión 2: Desarrollo de las Capacidades Físicas",
            "objetivo": "Desarrollar la potencia y velocidad de reacción y desplazamiento en un contexto de juego real adaptado.",
            "materiales": "Red baja, balones, aros, banco bajo, conos",
            "procedimientos": "2 equipos de 3, grupos de 3 en estaciones, individual",
            "metodo": "Entrenamiento Situación real de juego",
            "dosificacion": "Tiempo total: 65 min. · Intensidad alta",
            "actividades": [
                {
                    "id": "act-4-2-1",
                    "nombre": "Mini partido continuo",
                    "capacidad": "Resistencia progresiva",
                    "descripcion": "Mini-partido 3 vs 3. El rally no para hasta que alguien falla. Objetivo: mantener el balón en juego el mayor tiempo posible.",
                    "dosificacion": "Duración: 30 min. · 4 periodos · 5 min. c/u · 1 min. descanso",
                    "video": "https://youtube.com/shorts/pHMzvmFVj5M?si=fxkJE_erQTPthy9F"
                },
                {
                    "id": "act-4-2-2",
                    "nombre": "Circuito de potencia inferior",
                    "capacidad": "Fuerza del tren inferior",
                    "descripcion": "3 rondas: 1) 10 sentadillas con salto. 2) 5 saltos a banco bajo con bajada controlada. 3) 15 saltos en escalera de aros.",
                    "dosificacion": "Duración: 20 min. · 3 rondas · 1 min. descanso entre rondas",
                    "video": "https://youtube.com/shorts/4NAeYqgTey4?feature=share"
                },
                {
                    "id": "act-4-2-3",
                    "nombre": "Velocidad en situación de juego",
                    "capacidad": "Velocidad",
                    "descripcion": "Niño de espaldas a la red a 3 m. El entrenador lanza el balón hacia la cancha. Al contacto con el suelo, el niño gira y corre a contactarlo.",
                    "dosificacion": "Duración: 15 min. · 3 series · 5 repeticiones",
                    "video": "https://youtube.com/shorts/Ef_KXmGLWo4?si=wlyUY6qJ7mtrf8uY"
                }
            ]
        },
        {
            "id": "sesion-4-3",
            "nombre": "Sesión 3: Desarrollo de las Capacidades Técnicas y Tácticas",
            "objetivo": "Introducir la dirección intencional del golpe, el saque en situación de juego y el inicio de la comunicación táctica básica.",
            "materiales": "Balones de mini-voleibol, red, conos de zona, aros",
            "procedimientos": "Parejas, 2 equipos de 3 con zonas marcadas",
            "metodo": "Enseñanza. Entrenamiento integrado con reflexión táctica",
            "dosificacion": "Tiempo total: 65 min.",
            "actividades": [
                {
                    "id": "act-4-3-1",
                    "nombre": "Pase de antebrazo en serie",
                    "capacidad": "Direccionamiento con antebrazo",
                    "descripcion": "Uno lanza, el otro realiza 5 pases de antebrazo hacia un aro marcado. Retroalimentación inmediata: 'brazos más juntos', flexiona rodillas.",
                    "dosificacion": "Duración: 20 min. · 3 series · 5 pases consecutivos",
                    "video": "https://youtu.be/umISdkUHHL4"
                },
                {
                    "id": "act-4-3-2",
                    "nombre": "Saque en partido",
                    "capacidad": "Saque por abajo",
                    "descripcion": "Juego 3 vs 3. Cada punto comienza con saque por abajo. Saque que entra = 1 pto.; equipo contrario no devuelve = 2 ptos.",
                    "dosificacion": "Duración: 20 min. · Juego hasta 10 puntos · 2 sets",
                    "video": ""
                },
                {
                    "id": "act-4-3-3",
                    "nombre": "Juego táctico libre",
                    "capacidad": "Dirección intencional / Comunicación verbal",
                    "descripcion": "Partido 3 vs 3 con posiciones asignadas por zonas. Regla: comunicar en cada toque (mío, tuyo, fuera). Post-partido: el entrenador pregunta sobre decisiones tomadas.",
                    "dosificacion": "Duración: 25 min. · 2 periodos · 10 min. c/u",
                    "video": "https://youtube.com/shorts/pHMzvmFVj5M?si=fxkJE_erQTPthy9F"
                }
            ]
        }
    ]
    
    # Week 5 sessions (from Table 14 - Simulación Competitiva)
    w5_sessions = [
        {
            "id": "sesion-5-1",
            "nombre": "Sesión 1: Preparación Táctica - Roles Rotativos",
            "objetivo": "Acercar las condiciones de entrenamiento a la realidad competitiva integrando roles en cancha.",
            "materiales": "Cancha reglamentaria baby completa, red a altura correspondiente, 6-8 balones, pizarrón de puntos, silbato",
            "procedimientos": "Dos equipos de 4 en cancha completa, rotación estructurada",
            "metodo": "Simulación competitiva con reflexión táctica autónoma",
            "dosificacion": "Tiempo total: 40 min. · Sets cortos",
            "actividades": [
                {
                    "id": "act-5-1-1",
                    "nombre": "Partido Simulado con Protocolo de Saque y Roles Rotativos",
                    "capacidad": "Sistema de tres toques / Estrategia de saque",
                    "descripcion": "Se juega un partido completo 4 vs 4 con reglas adaptadas para baby. Antes de cada saque la sacadora anuncia en voz alta la zona a la que va a sacar ('voy a zona 5'). Si el saque llega a la zona declarada, el equipo sacador recibe un punto bonus adicional. Cada 8 puntos se rotan los roles dentro del equipo (libero, armadora, atacante). El partido se pausa dos veces para tiempo de coaching de 90 segundos donde el equipo habla entre sí sin intervención del entrenador/a sobre qué ajustar tácticamente.",
                    "dosificacion": "3 sets de 10 puntos. 2 pausas de coaching por set.",
                    "video": "https://youtu.be/tOykQo-mIvk"
                }
            ]
        },
        {
            "id": "sesion-5-2",
            "nombre": "Sesión 2: Desarrollo Técnico y Físico bajo Presión",
            "objetivo": "Entrenar la técnica de recepción y armado rápido bajo presión temporal y toma de decisión visual.",
            "materiales": "Balones (6-8), colchoneta, cronómetro con display visible, conos, red",
            "procedimientos": "Grupos de 3 rotando por estaciones controladas",
            "metodo": "Entrenamiento bajo presión temporal con feedback inmediato",
            "dosificacion": "Tiempo total: 20 min. · Alta intensidad cognitiva",
            "actividades": [
                {
                    "id": "act-5-2-1",
                    "nombre": "Estaciones de Presión: Recepción, Aterrizaje y Armado Bajo Tiempo",
                    "capacidad": "Automatización bajo presión / Aterrizaje controlado",
                    "descripcion": "Tres estaciones con cronómetro visible. Estación 1: recibir 5 balones lanzados por el entrenador/a en 30 segundos, mancheta dirigida al armador señalado. Estación 2: salto para remate simulado con aterrizaje correcto en colchoneta, 6 repeticiones controlando que no haya ruido de aterrizaje ni valgos de rodilla. Estación 3: armadora que recibe el balón y decide en 2 segundos a qué zona colocar según la señal visual del entrenador/a (mano derecha = zona 4, mano izquierda = zona 2).",
                    "dosificacion": "3 rotaciones x 5 min + 1 min de trote activo entre estaciones.",
                    "video": "https://youtube.com/shorts/cUpHxDH-ig4?feature=share"
                }
            ]
        },
        {
            "id": "sesion-5-3",
            "nombre": "Sesión 3: Desarrollo Físico - Desplazamientos Defensivos",
            "objetivo": "Desarrollar la velocidad de desplazamiento lateral y atrás manteniendo una postura baja defensiva.",
            "materiales": "Conos o platillos, silbato, balones de esponja",
            "procedimientos": "Parejas o tríos en estaciones paralelas",
            "metodo": "Entrenamiento de agilidad y repetición",
            "dosificacion": "Tiempo total: 20 min.",
            "actividades": [
                {
                    "id": "act-5-3-1",
                    "nombre": "Desplazamientos Laterales y Atrás",
                    "capacidad": "Activación neuromuscular / Postura defensiva",
                    "descripcion": "El jugador parte desde el cono C1, se desplaza lateralmente (sin cruzar los pies, en posición de defensa) hacia C2, toca el cono. El regreso puede hacerse al mismo ritmo o más despacio según el nivel. Se enfatiza mantener la postura baja y los pasos en tijera o chassé. El contacto con el cono (tocarlo con la mano) es el elemento motivador; puede reemplazarse por golpear un globo o tocar una pelota en el suelo.",
                    "dosificacion": "3-4 repeticiones de 20-30 segundos con descanso activo (caminar).",
                    "video": "https://youtube.com/shorts/vNh6aNsafn4?si=uqWhD011qrSrt9xO"
                }
            ]
        }
    ]
    
    # Week 6 sessions (from Table 14 - Afinamiento y Confianza)
    w6_sessions = [
        {
            "id": "sesion-6-1",
            "nombre": "Sesión 1: Afinamiento Técnico - Voleo de Dedos",
            "objetivo": "Introducir el voleo de forma controlada y de baja intensidad enfocándose puramente en la técnica manual.",
            "materiales": "Balones de esponja, conos, colchonetas",
            "procedimientos": "Parejas sentadas o de rodillas frente a frente",
            "metodo": "Enseñanza analítica con feedback constante",
            "dosificacion": "Tiempo total: 20 min.",
            "actividades": [
                {
                    "id": "act-6-1-1",
                    "nombre": "Voleo Sentado y de Rodillas",
                    "capacidad": "Técnica de voleo / Control manual",
                    "descripcion": "En parejas, los niños se sentarán o se pondrán de rodillas y realizarán voleos suaves entre ellos. El objetivo es concentrarse en la técnica del voleo (posición de las manos, contacto con el balón) sin la necesidad de desplazarse. Esto ayuda a introducir el voleo de forma controlada y de baja intensidad.",
                    "dosificacion": "3 series de 10-15 voleos por pareja, con 30 s de descanso.",
                    "video": "https://youtube.com/shorts/7Xye0w0Lk80?si=PDP2hatCJphoRzO0"
                }
            ]
        },
        {
            "id": "sesion-6-2",
            "nombre": "Sesión 2: Afinamiento Técnico - Recepción Amortiguada",
            "objetivo": "Introducir la recepción de saque de forma gradual utilizando elementos de amortiguamiento.",
            "materiales": "Balones, pañuelos o toallas pequeñas, red baja",
            "procedimientos": "Fila individual frente al entrenador en zona defensiva",
            "metodo": "Aprendizaje progresivo con facilitación material",
            "dosificacion": "Tiempo total: 25 min.",
            "actividades": [
                {
                    "id": "act-6-2-1",
                    "nombre": "Recepción de Saque con Ayuda",
                    "capacidad": "Técnica de recepción / Postura corporal",
                    "descripcion": "El entrenador o un compañero lanzará balones suaves desde una distancia corta. El niño intentará recibir el balón utilizando la técnica de recepción de saque, pero se le permitirá utilizar un pañuelo o una toalla para amortiguar el impacto del balón. El objetivo es introducir la recepción de saque de forma gradual y de baja intensidad, enfocándose en la posición corporal.",
                    "dosificacion": "3 series de 5-7 recepciones por niño, con 1 min de descanso.",
                    "video": "https://youtu.be/FCb2s4SMbCQ?feature=shared"
                }
            ]
        },
        {
            "id": "sesion-6-3",
            "nombre": "Sesión 3: Coordinación y Desplazamiento Integral",
            "objetivo": "Desarrollar la coordinación global, el equilibrio dinámico y la resistencia combinando manejo de balón con desplazamientos.",
            "materiales": "Balones de esponja, conos, aros, red o cuerda baja",
            "procedimientos": "Circuito de estaciones en flujo continuo",
            "metodo": "Circuito de habilidades coordinativas",
            "dosificacion": "Tiempo total: 25 min.",
            "actividades": [
                {
                    "id": "act-6-3-1",
                    "nombre": "Circuito de Coordinación con Balón y Desplazamientos",
                    "capacidad": "Coordinación global / Equilibrio dinámico / Resistencia",
                    "descripcion": "Los niños realizarán un circuito que combina ejercicios de coordinación y manejo de balón. Incluirá: 1) Desplazamientos laterales y frontales con balón en las manos, 2) Pasar por aros en el suelo botando el balón, 3) Realizar 3 golpes bajos consecutivos contra una pared, 4) Lanzar el balón hacia arriba y atraparlo después de un giro.",
                    "dosificacion": "3 series de 2 minutos por estación, con 1 minuto de descanso entre series y 2 minutos entre circuitos.",
                    "video": "https://youtu.be/ZVa3yyPyrsE?feature=shared"
                }
            ]
        }
    ]
    
    # We will generate all 26 weeks
    for w in range(1, 27):
        meso = "ENTRANTE"
        if 5 <= w <= 11:
            meso = "DESARROLLADOR"
        elif 12 <= w <= 16:
            meso = "ESTABILIZADOR"
        elif 17 <= w <= 20:
            meso = "CONTROL"
        elif 21 <= w <= 26:
            meso = "PRECOMPETITIVO"
            
        stage = "E.P.F. GENERAL" if w <= 13 else "E.P.F. ESPECIFICA"
        
        # Month mapping
        month = "Marzo"
        if 5 <= w <= 8:
            month = "Abril"
        elif 9 <= w <= 13:
            month = "Mayo"
        elif 14 <= w <= 17:
            month = "Junio"
        elif 18 <= w <= 21:
            month = "Julio"
        elif 22 <= w <= 26:
            month = "Agosto"
            
        # Get dosage template and calculate minutes based on weekly time
        time_total = times[w - 1]
        dose_template = dosages[meso]
        
        week_dose = {}
        for cap, val in dose_template.items():
            week_dose[cap] = {
                "percent": val["percent"],
                "minutos": val["percent"] * time_total
            }
            
        # Get meso details template
        detail_template = meso_details[meso]
        week_detail = {}
        for cap, sub_caps in detail_template.items():
            week_detail[cap] = {}
            for sub_cap, val in sub_caps.items():
                # calculate minutes relative to the parent capacity's total minutes
                parent_mins = week_dose[cap]["minutos"]
                week_detail[cap][sub_cap] = {
                    "percent": val["percent"],
                    "minutos": val["percent"] * parent_mins
                }
                
        # Assign session detail
        # For weeks 1 to 6, we use the specific sessions
        # For weeks 7-26, we cycle or copy corresponding ones
        w_sessions = []
        if w == 1:
            w_sessions = w1_sessions
        elif w == 2:
            w_sessions = w2_sessions
        elif w == 3:
            w_sessions = w3_sessions
        elif w == 4:
            w_sessions = w4_sessions
        elif w == 5:
            w_sessions = w5_sessions
        elif w == 6:
            w_sessions = w6_sessions
        else:
            # We copy sessions from w1 to w6 depending on the mesociclo
            source_w = 1
            if meso == "ENTRANTE":
                source_w = ((w - 1) % 4) + 1
            elif meso == "DESARROLLADOR":
                source_w = 5 if (w % 2 == 1) else 2
            elif meso == "ESTABILIZADOR":
                source_w = 6 if (w % 2 == 0) else 3
            elif meso == "CONTROL":
                source_w = 4 if (w % 2 == 1) else 3
            elif meso == "PRECOMPETITIVO":
                source_w = 5 if (w % 2 == 0) else 6
                
            # Copy source sessions and replace week index in IDs
            src_sessions = []
            if source_w == 1:
                src_sessions = w1_sessions
            elif source_w == 2:
                src_sessions = w2_sessions
            elif source_w == 3:
                src_sessions = w3_sessions
            elif source_w == 4:
                src_sessions = w4_sessions
            elif source_w == 5:
                src_sessions = w5_sessions
            elif source_w == 6:
                src_sessions = w6_sessions
                
            # Clone and rewrite IDs
            for s in src_sessions:
                s_clone = s.copy()
                s_idx = s["id"].split("-")[-1]
                s_clone["id"] = f"sesion-{w}-{s_idx}"
                
                # Clone activities
                cloned_acts = []
                for act in s["actividades"]:
                    act_clone = act.copy()
                    act_idx = act["id"].split("-")[-1]
                    act_clone["id"] = f"act-{w}-{s_idx}-{act_idx}"
                    cloned_acts.append(act_clone)
                s_clone["actividades"] = cloned_acts
                w_sessions.append(s_clone)
                
        # Build week object
        week_obj = {
            "semana": w,
            "etapa": stage,
            "mesociclo": meso,
            "mes": month,
            "microcicloTipo": micro_types[w - 1],
            "fechas": dates[w - 1],
            "sesiones": len(w_sessions),
            "tiempo": time_total,
            "tiempoMesociclo": "1464" if meso == "ENTRANTE" else ("3780" if meso == "DESARROLLADOR" else ("2070" if meso == "ESTABILIZADOR" else ("576" if meso == "CONTROL" else "1134"))),
            "dosificacion": week_dose,
            "mesocicloDetalle": week_detail,
            "sesionesDetalle": w_sessions
        }
        weeks_data.append(week_obj)
        
    return weeks_data

def inject_voley_babys():
    json_path = r"Z:\AppDeportes\src\infrastructure\storage\mockData.json"
    backup_path = json_path + ".bak"
    
    # 1. Create backup
    if not os.path.exists(backup_path):
        shutil.copy(json_path, backup_path)
        print(f"Backup created at {backup_path}")
        
    # 2. Read existing json
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    # 3. Find voleibol discipline
    voley_discipline = None
    for d in data["disciplinas"]:
        if d["id"] == "voleibol":
            voley_discipline = d
            break
            
    if not voley_discipline:
        print("Error: Voleibol discipline not found in JSON!")
        return
        
    print("Found Voleibol discipline in JSON. Rebuilding categories...")
    
    # 4. Build Babys macrocycle
    babys_weeks = build_voley_babys_macro()
    
    babys_macro = {
        "id": "macro-voleibol-babys-1",
        "titulo": "Macrociclo Preparatorio Formativo - Babys",
        "periodo": "PREPARATORIO",
        "descripcion": "Planificación de 26 semanas enfocada en la iniciación deportiva y familiarización con las habilidades motrices básicas del voleibol en la categoría Babys.",
        "objetivos": [
            "OBJETIVO: Desarrollar de manera lúdica y progresiva las habilidades motrices básicas, la coordinación óculo-manual y segmentaria, así como el inicio técnico al voleo y golpe de antebrazos en niños de categoría Babys."
        ],
        "duracion": "26 semanas (Marzo - Agosto)",
        "metodologia": "Formativo-progresiva con enfoque lúdico y pre-deportivo",
        "observaciones": "Enfocado en el desarrollo psicomotriz y bases biomecánicas del voleibol.",
        "semanas": babys_weeks
    }
    
    # 5. Build Minis category (placeholder for now, will instantiate Minis next)
    # We keep cat-voleibol-2 as placeholder or call it cat-voleibol-minis
    # Let's write the categories list
    voley_discipline["categorias"] = [
        {
            "id": "cat-voleibol-babys",
            "nombre": "Categoría Babys (Iniciación)",
            "macrociclos": [babys_macro]
        },
        {
            "id": "cat-voleibol-minis",
            "nombre": "Categoría Minis (Avanzado)",
            "macrociclos": [
                {
                    "id": "macro-voleibol-minis-1",
                    "titulo": "Macrociclo Preparatorio Formativo - Minis",
                    "periodo": "PREPARATORIO",
                    "descripcion": "Planificación de 26 semanas enfocada en el perfeccionamiento de los fundamentos técnicos y tácticos en la categoría Minis.",
                    "objetivos": [
                        "OBJETIVO: Desarrollar de manera integral las habilidades físicas y técnicas del voleibol en la categoría Minis."
                    ],
                    "duracion": "26 semanas",
                    "metodologia": "Formativo-competitivo con bases técnicas",
                    "observaciones": "En desarrollo de instanciación.",
                    "semanas": [] # We will populate Minis next!
                }
            ]
        }
    ]
    
    # 6. Save back to json
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        
    print(f"Voleibol Babys injected successfully in {json_path}!")

if __name__ == '__main__':
    inject_voley_babys()
