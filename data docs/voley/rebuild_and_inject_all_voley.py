import json
import shutil
import os
import re

def parse_minis_activities():
    txt_path = r"C:\Users\jhona\.gemini\antigravity\brain\596e649f-8e1c-413d-87f4-a23d751a8058\scratch\voley_minis_activities.txt"
    if not os.path.exists(txt_path):
        print(f"Error: {txt_path} not found!")
        return {}
        
    with open(txt_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        
    micros = {}
    current_micro_num = None
    current_content = ""
    current_objective = ""
    current_activities = []
    
    for line in lines:
        line_strip = line.strip()
        if not line_strip:
            continue
            
        micro_match = re.search(r'>>>\s*(?:MICROCICLO|MICRO)\s+(\d+)', line_strip, re.IGNORECASE)
        if micro_match:
            if current_micro_num is not None:
                micros[current_micro_num] = {
                    "content": current_content,
                    "objective": current_objective,
                    "activities": current_activities
                }
            current_micro_num = int(micro_match.group(1))
            current_content = ""
            current_objective = ""
            current_activities = []
            continue
            
        if current_micro_num is not None:
            if line_strip.lower().startswith("contenido:"):
                current_content = line_strip[10:].strip()
            elif line_strip.lower().startswith("objetivo:"):
                current_objective = line_strip[9:].strip()
            elif line_strip.startswith("Row "):
                row_match = re.match(r"Row\s+(\d+):\s*\[(.*)\]", line_strip)
                if row_match:
                    row_idx = int(row_match.group(1))
                    if row_idx == 0:
                        continue # Skip header
                    content_parts_str = row_match.group(2)
                    parts = re.findall(r"'(.*?)'", content_parts_str)
                    if not parts:
                        parts = re.findall(r'"(.*?)"', content_parts_str)
                        
                    if len(parts) >= 1:
                        act_text = parts[0]
                        act_video = parts[1] if len(parts) > 1 else ""
                        
                        act_name = act_text.split(":")[0].strip() if ":" in act_text else "Actividad"
                        
                        current_activities.append({
                            "id_in_micro": row_idx,
                            "raw_text": act_text,
                            "name": act_name,
                            "video": act_video
                        })
                        
    if current_micro_num is not None:
        micros[current_micro_num] = {
            "content": current_content,
            "objective": current_objective,
            "activities": current_activities
        }
        
    return micros

def build_voley_babys_weeks():
    # Setup semanas 1 to 26 for Babys
    dates = [
        "1 - 7", "8 - 14", "15 - 21", "22 - 28", # Marzo
        "29 - 4", "5 - 11", "12 - 18", "19 - 25", # Abril
        "26 - 2", "3 - 9", "10 - 16", "17 - 23", "24 - 30", # Mayo
        "31 - 6", "7 - 13", "14 - 20", "21 - 27", # Junio
        "28 - 4", "5 - 11", "12 - 18", "19 - 25", # Julio
        "26 - 1", "2 - 8", "9 - 15", "16 - 22", "23 - 29" # Agosto
    ]
    
    micro_types = [
        "O", "O", "O", "R",
        "O", "O", "O", "R", "O", "O", "R",
        "O", "O", "O", "R", "R",
        "O", "O", "O", "R",
        "O", "R", "A", "O", "A", "R"
    ]
    
    times = [
        366, 366, 366, 366,
        630, 630, 630, 630, 630, 630, 630,
        414, 414, 414, 414, 414,
        144, 144, 144, 144,
        189, 189, 189, 189, 189, 189
    ]
    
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
    
    # Core weeks sessions data
    w1_micro_sesiones = {
        "L": [{
            "nombre": "Desarrollo de las Capacidades Motrices",
            "actividades": [
                {"descripcion": "Lanzar y atrapar con globos: En parejas, los niños lanzan y atrapan un globo sin dejar que caiga al suelo. Comienzan con dos manos, luego una sola. Variante: lanzar hacia arriba y palmear antes de atrapar. Dosif: Duración: 20 min. · 3 series", "videoUrl": "https://youtu.be/FYV_6CbuI2s"},
                {"descripcion": "Danza de segmentos: El entrenador nombra una parte del cuerpo y los niños la mueven al ritmo de la música. Se van combinando dos segmentos simultáneamente. Dosif: Duración: 15 min. · 2 rondas", "videoUrl": ""},
                {"descripcion": "Toca el color cuando suene el silbato: Aros de colores en el piso. El entrenador dice un color y sopla el silbato: los niños corren al aro de ese color. Se varían la velocidad y la secuencia de colores. Dosif: Duración: 15 min. · 10 repeticiones por ronda · 2 rondas", "videoUrl": "https://youtube.com/shorts/DhujinpiKpM"}
            ]
        }],
        "M": [{
            "nombre": "Desarrollo de las Capacidades Físicas",
            "actividades": [
                {"descripcion": "Caminata animada con cambios de ritmo: Circuito de conos de colores: cono rojo trote, cono azul caminata, cono amarillo 5 saltos en el lugar. Se realizan 3 vueltas completas. Dosif: Duración: 20 min. · 3 vueltas al circuito", "videoUrl": "https://youtube.com/shorts/Ef_KXmGLWo4?si=wlyUY6qJ7mtrf8uY"},
                {"descripcion": "Saltos en aros: Aros en línea. Los niños saltan de aro en aro con ambos pies, luego pie derecho, luego pie izquierdo. Final: saltar al aro más lejano posible. Dosif: Duración: 15 min. · 4 series · 3 repeticiones c/u", "videoUrl": "https://youtube.com/shorts/ZN2zZ96jurY"},
                {"descripcion": "Carrera del ratón: Carrera de 10 m desde parado. Variantes: desde pie, sentado, de espaldas a la meta. Dosif: Duración: 15 min. · 3 series · 3 repeticiones · 30 s descanso", "videoUrl": ""}
            ]
        }],
        "V": [{
            "nombre": "Desarrollo de las Capacidades Técnicas",
            "actividades": [
                {"descripcion": "Mi globo no cae: Cada niño mantiene un globo en el aire golpeándolo con las dos manos abiertas. Variante: solo mano derecha, luego izquierda, luego antebrazo. Dosif: Duración: 20 min. · Meta: 10 toques consecutivos", "videoUrl": "https://youtu.be/FYV_6CbuI2s"},
                {"descripcion": "Antebrazos: El entrenador demuestra postura: pies separados, rodillas flexionadas, brazos juntos y extendidos. Niños imitan sin balón. Luego el entrenador lanza suave y ellos dirigen con el antebrazo. Dosif: Duración: 20 min. · 3 series de 5 contactos", "videoUrl": "https://studio.youtube.com/video/0TMFOkRvbV8/edit"},
                {"descripcion": "Saque Bajo: El niño sostiene el balón con la mano no dominante a la cintura y golpea con puño cerrado de la mano dominante. Primero sin desplazamiento, luego avanzando dos pasos. Dosif: Duración: 15 min. · 4 series · 5 intentos", "videoUrl": "https://studio.youtube.com/video/0TMFOkRvbV8/edit"}
            ]
        }]
    }

    w2_micro_sesiones = {
        "L": [{
            "nombre": "Desarrollo de las Capacidades Motrices",
            "actividades": [
                {"descripcion": "Tiro al blanco con pelotas: Lanzamiento de pelotas de esponja a diana en pared o aro sostenido. Distancia inicial 2 m; si aciertan 3/5 retroceden 0,5 m. Mano dominante y no dominante. Dosif: Duración: 20 min. · 5 intentos por turno · 3 rondas", "videoUrl": "https://studio.youtube.com/video/xZF4Qap4oro/edit"},
                {"descripcion": "El robot articulado: Caminar levantando rodillas moviendo el brazo contrario (brazo der.-rodilla izq.). Agregar movimiento de cabeza al ritmo. Primero lento, luego con música. Dosif: Duración: 15 min. · Recorrido de 15 m · 4 repeticiones", "videoUrl": "https://studio.youtube.com/video/xZF4Qap4oro/edit"},
                {"descripcion": "Semáforo de reacciones: Verde saltar. Amarillo girar 360°. Rojo posición de espera. Combinaciones: verde+rojo. El entrenador alterna cartulinas con velocidad progresiva. Dosif: Duración: 15 min. · 20 señales por ronda · 2 rondas", "videoUrl": "https://youtube.com/shorts/Ef_KXmGLWo4?si=wlyUY6qJ7mtrf8uY"}
            ]
        }],
        "M": [{
            "nombre": "Desarrollo de las Capacidades Físicas",
            "actividades": [
                {"descripcion": "Circuito de trabajo continuo: 4 estaciones de 3 min: 1) Trote alrededor de conos. 2) Saltos en el lugar. 3) Desplazamiento lateral. 4) Marcha de rodillas. Dosif: Duración: 25 min. · 2 rondas completas", "videoUrl": "https://youtube.com/shorts/Ef_KXmGLWo4?si=wlyUY6qJ7mtrf8uY"},
                {"descripcion": "Squat con aplausos: Sentadillas pies al ancho de hombros: bajar en 2 tiempos, al subir aplauden. Variante final: sentadilla con salto. Dosif: Duración: 15 min. · 3 series · 8 repeticiones", "videoUrl": "https://youtube.com/shorts/4NAeYqgTey4?feature=share"},
                {"descripcion": "Carrera del cartero: Salir de la base, recoger ficha de un cono (5 m), regresar, ir por otra ficha en otra dirección. Competencia de velocidad. Dosif: Duración: 15 min. · 2 niños por turno · 4 repeticiones", "videoUrl": ""}
            ]
        }],
        "V": [{
            "nombre": "Desarrollo de las Capacidades Técnicas",
            "actividades": [
                {"descripcion": "Contra la pared: Golpear el balón con dos manos abiertas desde abajo contra la pared. Objetivo: que el balón rebote siempre en la misma zona. Dosif: Duración: 20 min. · Series de 10 toques continuos", "videoUrl": "https://youtube.com/shorts/2xn-QuVYTpA?feature=share"},
                {"descripcion": "Antebrazo en parejas: A 2 m de distancia: un niño lanza suave y el otro recibe con antebrazo hacia arriba. Contar pases seguidos. Meta: 5 pases sin que caiga. Dosif: Duración: 20 min. · 3 series · Meta 5 pases seguidos", "videoUrl": "https://youtu.be/p_J94bbWtDg"},
                {"descripcion": "Saque a la zona: Cuerda a 1,5 m de altura. Saque desde 3 m intentando pasar por encima. Si pasan los 5, avanzan 0,5 m. Dosif: Duración: 20 min. · 3 series · 5 intentos c/u", "videoUrl": ""}
            ]
        }]
    }

    w3_micro_sesiones = {
        "L": [{
            "nombre": "Desarrollo de las Capacidades Motrices",
            "actividades": [
                {"descripcion": "Malabares con pelota y aro: Lanzar pelota de tenis al aire pasándola por el aro sostenido en la otra mano. Aro quieto primero, luego moviéndolo. Dosif: Duración: 20 min. · 3 series · 10 intentos", "videoUrl": "https://studio.youtube.com/video/xZF4Qap4oro/edit"},
                {"descripcion": "Tobogán de movimientos: Secuencia: 1) Paso der+brazo izq. arriba. 2) Paso izq.+brazo der. adelante. 3) Giro+palmas. 4) Salto+brazos. Loop al ritmo de la música. Dosif: Duración: 15 min. · Loop continuo · 5 repeticiones", "videoUrl": ""},
                {"descripcion": "Doble señal, doble acción: Palmada avanzar. Silbato retroceder. Palmada+silbato saltar en el lugar. El entrenador varía frecuencia y combinaciones. Dosif: Duración: 15 min. · 20 señales por ronda · 2 rondas", "videoUrl": "https://youtube.com/shorts/A8z_SkfBslo"}
            ]
        }],
        "M": [{
            "nombre": "Desarrollo de las Capacidades Físicas",
            "actividades": [
                {"descripcion": "Trote Narrativo: El entrenador narra: van por el bosque (trote suave), llega el lobo (acelerar), cruzamos el río (saltos), descansamos en la roca (marcha). Dosif: Duración: 25 min. · 1 vuelta continua", "videoUrl": "https://youtube.com/shorts/Ef_KXmGLWo4?si=wlyUY6qJ7mtrf8uY"},
                {"descripcion": "Agilidad con saltos: Pies juntos por cuadro, un pie por cuadro, lateral. Al final: salto a aro marcado con aterrizaje controlado. Dosif: Duración: 20 min. · 4 repeticiones completas", "videoUrl": "https://youtube.com/shorts/ZN2zZ96jurY"},
                {"descripcion": "Relevos de velocidad: Equipos de 4. Relevos de ida y vuelta en 15 m pasando testigo. 3 rondas. Variante: salir de cuclillas o de espaldas. Dosif: Duración: 15 min. · 3 rondas · Descanso 45 s", "videoUrl": "https://youtube.com/shorts/vNh6aNsafn4?si=-vmUlwZFf_eRI1j0"}
            ]
        }],
        "V": [{
            "nombre": "Desarrollo de las Capacidades Técnicas",
            "actividades": [
                {"descripcion": "Control en movimiento: Desplazarse caminando mientras golpean el balón hacia arriba con las dos manos. Cruzar de un extremo al otro sin que caiga. Dosif: Duración: 20 min. · 3 travesías", "videoUrl": "https://youtu.be/UYYDaTw8D0o"},
                {"descripcion": "Antebrazo con desplazamiento: El entrenador lanza el balón a distintas posiciones. El niño se desplaza, frena, se posiciona y dirige con antebrazo hacia arriba. Dosif: Duración: 20 min. · 3 series · 5 intentos", "videoUrl": "https://youtu.be/UYYDaTw8D0o"},
                {"descripcion": "Saque con red real: Desde línea de 4 m el niño saca intentando pasar la red. Si pasa 4/5, retrocede 50 cm. Dosif: Duración: 20 min. · 4 series · 5 saques", "videoUrl": ""}
            ]
        }]
    }

    w4_micro_sesiones = {
        "L": [{
            "nombre": "Desarrollo de las Capacidades Motrices",
            "actividades": [
                {"descripcion": "Pases en movimiento con pelota pequeña: En parejas, lanzarse pelota de tenis mientras ambos caminan en la misma dirección. Variantes: rebote en suelo. Dosif: Duración: 20 min. · 3 series · 10 pases", "videoUrl": "https://youtu.be/p_J94bbWtDg"},
                {"descripcion": "Secuencia segmentaria: Circuito: 1) Brazos en círculos trotando. 2) Rodillas altas tocando palmas. 3) Giro de torso. 4) Posición de voleibol. Dosif: Duración: 15 min. · 3 vueltas", "videoUrl": "https://youtube.com/shorts/XcDhlfaw9F0"},
                {"descripcion": "Reacción con decisión táctica: Al silbatazo el niño sale corriendo; el entrenador señala un cono de color al mismo tiempo. Variante: si muestra pelota cono rojo; si no cono azul. Dosif: Duración: 15 min. · 5 intentos · 2 rondas", "videoUrl": "https://youtube.com/shorts/A8z_SkfBslo"}
            ]
        }],
        "M": [{
            "nombre": "Desarrollo de las Capacidades Físicas",
            "actividades": [
                {"descripcion": "Mini partido continuo: Mini-partido 3 vs 3. El rally no para hasta que alguien falla. Objetivo: mantener el balón en juego el mayor tiempo posible. Dosif: Duración: 30 min. · 4 periodos · 5 min. c/u", "videoUrl": "https://youtube.com/shorts/pHMzvmFVj5M?si=fxkJE_erQTPthy9F"},
                {"descripcion": "Circuito de potencia inferior: 3 rondas: 1) 10 sentadillas con salto. 2) 5 saltos a banco bajo con bajada controlada. 3) 15 saltos en escalera de aros. Dosif: Duración: 20 min. · 3 rondas", "videoUrl": "https://youtube.com/shorts/4NAeYqgTey4?feature=share"},
                {"descripcion": "Velocidad en situación de juego: Niño de espaldas a la red a 3 m. El entrenador lanza el balón hacia la cancha. Al contacto con el suelo, el niño gira y corre a contactarlo. Dosif: Duración: 15 min. · 3 series · 5 repeticiones", "videoUrl": "https://youtube.com/shorts/Ef_KXmGLWo4?si=wlyUY6qJ7mtrf8uY"}
            ]
        }],
        "V": [{
            "nombre": "Desarrollo de las Capacidades Técnicas y Tácticas",
            "actividades": [
                {"descripcion": "Pase de antebrazo en serie: Uno lanza, el otro realiza 5 pases de antebrazo hacia un aro marcado. Retroalimentación inmediata: 'brazos más juntos', flexiona rodillas. Dosif: Duración: 20 min. · 3 series · 5 pases", "videoUrl": "https://youtu.be/umISdkUHHL4"},
                {"descripcion": "Saque en partido: Juego 3 vs 3. Cada punto comienza con saque por abajo. Saque que entra = 1 pto.; equipo contrario no devuelve = 2 ptos. Dosif: Duración: 20 min. · 2 sets", "videoUrl": ""},
                {"descripcion": "Juego táctico libre: Partido 3 vs 3 con posiciones asignadas por zonas. Regla: comunicar en cada toque (mío, tuyo, fuera). Dosif: Duración: 25 min. · 2 periodos", "videoUrl": "https://youtube.com/shorts/pHMzvmFVj5M?si=fxkJE_erQTPthy9F"}
            ]
        }]
    }

    w5_micro_sesiones = {
        "L": [{
            "nombre": "Preparación Táctica - Roles Rotativos",
            "actividades": [
                {"descripcion": "Partido Simulado con Protocolo de Saque y Roles Rotativos: Partido completo 4 vs 4. Antes de cada saque la sacadora anuncia la zona destino ('voy a zona 5'). Si entra, punto bonus. Cada 8 puntos se rotan roles. Dos sets de coaching interno. Dosif: 3 sets de 10 puntos.", "videoUrl": "https://youtu.be/tOykQo-mIvk"}
            ]
        }],
        "M": [{
            "nombre": "Desarrollo Técnico y Físico bajo Presión",
            "actividades": [
                {"descripcion": "Estaciones de Presión: Recepción, Aterrizaje y Armado Bajo Tiempo: Estación 1: recibir 5 balones en 30s dirigido al armador. Estación 2: remate simulado con caída silenciosa (6 rep). Estación 3: armador decide en 2s según señal del entrenador. Dosif: 3 rotaciones x 5 min.", "videoUrl": "https://youtube.com/shorts/cUpHxDH-ig4?feature=share"}
            ]
        }],
        "V": [{
            "nombre": "Desarrollo Físico - Desplazamientos Defensivos",
            "actividades": [
                {"descripcion": "Desplazamientos Laterales y Atrás: Recorrido en zigzag (C1 a C2 lateral, volver). Enfatizar postura baja y pasos en tijera. Tocar conos con la mano como motivación. Dosif: 3-4 repeticiones de 20-30 segundos.", "videoUrl": "https://youtube.com/shorts/vNh6aNsafn4?si=uqWhD011qrSrt9xO"}
            ]
        }]
    }

    w6_micro_sesiones = {
        "L": [{
            "nombre": "Afinamiento Técnico - Voleo de Dedos",
            "actividades": [
                {"descripcion": "Voleo Sentado y de Rodillas: En parejas, sentados o de rodillas realizan voleos suaves enfocándose en la técnica de manos (copa sobre la frente) sin desplazamientos. Dosif: 3 series de 10-15 voleos.", "videoUrl": "https://youtube.com/shorts/7Xye0w0Lk80?si=PDP2hatCJphoRzO0"}
            ]
        }],
        "M": [{
            "nombre": "Afinamiento Técnico - Recepción Amortiguada",
            "actividades": [
                {"descripcion": "Recepción de Saque con Ayuda: Recibir saques suaves del entrenador usando una toalla o pañuelo para amortiguar el impacto del balón, concentrándose en la postura baja. Dosif: 3 series de 5-7 recepciones.", "videoUrl": "https://youtu.be/FCb2s4SMbCQ?feature=shared"}
            ]
        }],
        "V": [{
            "nombre": "Coordinación y Desplazamiento Integral",
            "actividades": [
                {"descripcion": "Circuito de Coordinación con Balón: Estación 1: desplazamientos botando balón. Estación 2: pasar por aros botando. Estación 3: 3 golpes bajos en pared. Estación 4: lanzamiento alto y giro. Dosif: 3 series de 2 min por estación.", "videoUrl": "https://youtu.be/ZVa3yyPyrsE?feature=shared"}
            ]
        }]
    }
    
    weeks_data = []
    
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
            
        time_total = times[w - 1]
        dose_template = dosages[meso]
        
        week_dose = {}
        for cap, val in dose_template.items():
            week_dose[cap] = {
                "percent": val["percent"],
                "minutos": val["percent"] * time_total
            }
            
        # Select active sessions mapping
        w_sesiones = {}
        if w == 1:
            w_sesiones = w1_micro_sesiones
        elif w == 2:
            w_sesiones = w2_micro_sesiones
        elif w == 3:
            w_sesiones = w3_micro_sesiones
        elif w == 4:
            w_sesiones = w4_micro_sesiones
        elif w == 5:
            w_sesiones = w5_micro_sesiones
        elif w == 6:
            w_sesiones = w6_micro_sesiones
        else:
            # Cycle copy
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
                
            src_dict = {}
            if source_w == 1: src_dict = w1_micro_sesiones
            elif source_w == 2: src_dict = w2_micro_sesiones
            elif source_w == 3: src_dict = w3_micro_sesiones
            elif source_w == 4: src_dict = w4_micro_sesiones
            elif source_w == 5: src_dict = w5_micro_sesiones
            elif source_w == 6: src_dict = w6_micro_sesiones
            
            # Deep copy
            w_sesiones = {}
            for d in ['L', 'M', 'V']:
                w_sesiones[d] = []
                for comp in src_dict[d]:
                    comp_copy = comp.copy()
                    comp_copy["actividades"] = [act.copy() for act in comp["actividades"]]
                    w_sesiones[d].append(comp_copy)
                    
        week_obj = {
            "semana": w,
            "etapa": stage,
            "mesociclo": meso,
            "mes": month,
            "microcicloTipo": micro_types[w - 1],
            "fechas": dates[w - 1],
            "sesiones": 3,
            "tiempo": time_total,
            "tiempoMesociclo": "1464" if meso == "ENTRANTE" else ("3780" if meso == "DESARROLLADOR" else ("2070" if meso == "ESTABILIZADOR" else ("576" if meso == "CONTROL" else "1134"))),
            "dosificacion": week_dose,
            "mesocicloDetalle": {},
            "microcicloSesiones": w_sesiones
        }
        weeks_data.append(week_obj)
        
    return weeks_data

def build_voley_minis_weeks():
    parsed_acts = parse_minis_activities()
    
    weekly_breakdowns = [
        (270, 81, 95, 40, 27, 27, "ENTRANTE", "O", "1 - 7", "Marzo"),
        (270, 95, 108, 40, 14, 13, "ENTRANTE", "O", "8 - 14", "Marzo"),
        (270, 81, 95, 40, 27, 27, "ENTRANTE", "O", "15 - 21", "Marzo"),
        
        (324, 95, 94, 54, 14, 67, "DESARROLLADOR", "O", "22 - 28", "Marzo"),
        (270, 108, 108, 27, 14, 13, "DESARROLLADOR", "O", "29 - 4", "Abril"),
        (270, 122, 94, 27, 14, 13, "DESARROLLADOR", "O", "5 - 11", "Abril"),
        (270, 95, 81, 40, 27, 27, "DESARROLLADOR", "R", "12 - 18", "Abril"),
        
        (270, 81, 95, 40, 27, 27, "ESTABILIZADOR", "O", "19 - 25", "Abril"),
        (270, 81, 108, 54, 13, 14, "ESTABILIZADOR", "O", "26 - 2", "Mayo"),
        (342, 95, 180, 67, 0, 0, "ESTABILIZADOR", "O", "3 - 9", "Mayo"),
        (270, 81, 95, 54, 27, 13, "ESTABILIZADOR", "R", "10 - 16", "Mayo"),
        
        (270, 67, 81, 68, 27, 27, "CONTROL", "O", "17 - 23", "Mayo"),
        (270, 67, 81, 95, 13, 14, "CONTROL", "O", "24 - 30", "Mayo"),
        (270, 67, 95, 108, 0, 0, "CONTROL", "O", "31 - 6", "Junio"),
        (270, 67, 81, 95, 14, 13, "CONTROL", "R", "7 - 13", "Junio"),
        
        (270, 67, 68, 95, 27, 13, "PRECOMPETITIVO", "O", "14 - 20", "Junio"),
        (270, 67, 68, 95, 13, 27, "PRECOMPETITIVO", "R", "21 - 27", "Junio"),
        (270, 67, 81, 108, 14, 0, "PRECOMPETITIVO", "A", "28 - 4", "Julio"),
        (284, 68, 81, 121, 14, 0, "PRECOMPETITIVO", "O", "5 - 11", "Julio"),
        (270, 54, 95, 121, 0, 0, "PRECOMPETITIVO", "A", "12 - 18", "Julio"),
        (270, 54, 81, 108, 13, 14, "PRECOMPETITIVO", "A", "19 - 25", "Julio"),
        (270, 54, 67, 95, 27, 27, "PRECOMPETITIVO", "R", "26 - 1", "Agosto")
    ]
    
    weeks_data = []
    
    for idx, (total, fis, tec, tac, teo, psi, meso, m_type, date_str, month_str) in enumerate(weekly_breakdowns):
        w_num = idx + 1
        stage = "E.P.F. GENERAL" if w_num <= 11 else "E.P.F. ESPECIFICA"
        
        week_dose = {
            "fisica": {"percent": fis/total, "minutos": fis},
            "tecnica": {"percent": tec/total, "minutos": tec},
            "tactica": {"percent": tac/total, "minutos": tac},
            "teorica": {"percent": teo/total, "minutos": teo},
            "psicologica": {"percent": psi/total, "minutos": psi}
        }
        
        # Resolve source microcycle
        lookup_w = w_num
        if w_num == 15:
            lookup_w = 14
        elif w_num in [21, 22]:
            lookup_w = 20
            
        w_info = parsed_acts.get(lookup_w, {
            "content": "Fundamentación técnica de voleibol",
            "objective": "Desarrollar habilidades básicas.",
            "activities": []
        })
        
        acts = w_info["activities"]
        
        # Split activities L, M, V
        # Usually we have 9 activities in General Prep (Micro 1-11) and Specific (12-20)
        # s1: Lunes (1,2,3), s2: Martes (4,5,6), s3: Viernes (7,8,9)
        day_acts = {"L": [], "M": [], "V": []}
        
        # Lunes
        for a_idx in range(0, min(3, len(acts))):
            a = acts[a_idx]
            clean_desc = re.sub(r'^\d+\.\s*', '', a["raw_text"]).strip()
            day_acts["L"].append({
                "descripcion": clean_desc,
                "videoUrl": a["video"]
            })
            
        # Martes
        for a_idx in range(3, min(6, len(acts))):
            a = acts[a_idx]
            clean_desc = re.sub(r'^\d+\.\s*', '', a["raw_text"]).strip()
            day_acts["M"].append({
                "descripcion": clean_desc,
                "videoUrl": a["video"]
            })
            
        # Viernes
        for a_idx in range(6, min(9, len(acts))):
            a = acts[a_idx]
            clean_desc = re.sub(r'^\d+\.\s*', '', a["raw_text"]).strip()
            day_acts["V"].append({
                "descripcion": clean_desc,
                "videoUrl": a["video"]
            })
            
        # Fill defaults if empty
        for d in ['L', 'M', 'V']:
            if not day_acts[d]:
                day_acts[d].append({
                    "descripcion": f"Entrenamiento técnico de voleibol. Práctica de desplazamientos, voleo y recepción dirigida en parejas en cancha. Objetivo: {w_info['objective']}",
                    "videoUrl": ""
                })
                
        # Structure microcicloSesiones
        w_sesiones = {
            "L": [{
                "nombre": f"Sesión Lunes: {w_info['content'][:60]}",
                "actividades": day_acts["L"]
            }],
            "M": [{
                "nombre": f"Sesión Martes: {w_info['content'][:60]}",
                "actividades": day_acts["M"]
            }],
            "V": [{
                "nombre": f"Sesión Viernes: {w_info['content'][:60]}",
                "actividades": day_acts["V"]
            }]
        }
        
        week_obj = {
            "semana": w_num,
            "etapa": stage,
            "mesociclo": meso,
            "mes": month_str,
            "microcicloTipo": m_type,
            "fechas": date_str,
            "sesiones": 3,
            "tiempo": total,
            "tiempoMesociclo": "810" if meso == "ENTRANTE" else ("1134" if meso == "DESARROLLADOR" else ("1152" if meso == "ESTABILIZADOR" else ("1080" if meso == "CONTROL" else "1908"))),
            "dosificacion": week_dose,
            "mesocicloDetalle": {},
            "microcicloSesiones": w_sesiones
        }
        weeks_data.append(week_obj)
        
    return weeks_data

def main():
    json_path = r"Z:\AppDeportes\src\infrastructure\storage\mockData.json"
    
    # Read existing
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    voley_discipline = None
    for d in data["disciplinas"]:
        if d["id"] == "voleibol":
            voley_discipline = d
            break
            
    if not voley_discipline:
        print("Voleibol discipline not found!")
        return
        
    print("Building Voleibol Babys weeks...")
    babys_weeks = build_voley_babys_weeks()
    
    print("Building Voleibol Minis weeks...")
    minis_weeks = build_voley_minis_weeks()
    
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
    
    minis_macro = {
        "id": "macro-voleibol-minis-1",
        "titulo": "Macrociclo Preparatorio Formativo - Minis",
        "periodo": "PREPARATORIO",
        "descripcion": "Planificación de 22 semanas enfocada en el perfeccionamiento de los fundamentos técnicos y tácticos en la categoría Minis Oro (12 años).",
        "objetivos": [
            "OBJETIVO: Desarrollar las capacidades físicas y técnicas básicas del voleibol, en los niños de la categoría Minis Oro, mediante el entrenamiento planificado del macrociclo, para consolidar el proceso de iniciación deportiva y asegurar una correcta ejecución de los fundamentos biomecánicos y motrices."
        ],
        "duracion": "22 semanas (Marzo - Agosto)",
        "metodologia": "Formativo-progresivo con bases técnicas, agilidad y táctica defensiva en W",
        "observaciones": "Ajustado al desarrollo biomecánico de 12 años con voleo, recepción y ataque.",
        "semanas": minis_weeks
    }
    
    voley_discipline["categorias"] = [
        {
            "id": "cat-voleibol-babys",
            "nombre": "Categoría Babys (Iniciación)",
            "macrociclos": [babys_macro]
        },
        {
            "id": "cat-voleibol-minis",
            "nombre": "Categoría Minis (Avanzado)",
            "macrociclos": [minis_macro]
        }
    ]
    
    # Save back
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        
    print("ALL VOLEY INJECTED SUCCESSFULLY!")

if __name__ == '__main__':
    main()
