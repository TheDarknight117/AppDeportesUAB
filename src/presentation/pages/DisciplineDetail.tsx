import { useParams, Link } from 'react-router';
import { useQuery } from '@tanstack/react-query';
import { useState } from 'react';
import { DisciplineUseCases } from '../../application/useCases/DisciplineUseCases';
import { Card } from '../../shared/components/ui/Card';
import { 
  ArrowLeft, Target, 
  Calendar, BarChart2, CheckCircle2, 
  CalendarDays, Play, X, Film, BookOpen
} from 'lucide-react';
import { cn } from '../../shared/utils/cn';
import type { SemanaData } from '../../domain/entities/types';

// Helper to determine the video provider and construct appropriate embed or external URLs
const getEmbedInfo = (url: string) => {
  if (!url) return { provider: 'none', url: '' };

  if (url.includes('drive.google.com')) {
    const driveIdMatch = url.match(/\/file\/d\/([a-zA-Z0-9_-]+)/) || url.match(/id=([a-zA-Z0-9_-]+)/);
    const driveId = driveIdMatch ? driveIdMatch[1] : '';
    return {
      provider: 'drive',
      url: `https://drive.google.com/file/d/${driveId}/preview`
    };
  }
  
  if (url.includes('youtube.com') || url.includes('youtu.be')) {
    let ytId = '';
    if (url.includes('youtu.be/')) {
      const match = url.match(/youtu\.be\/([a-zA-Z0-9_-]+)/);
      ytId = match ? match[1] : '';
    } else if (url.includes('shorts/')) {
      const match = url.match(/shorts\/([a-zA-Z0-9_-]+)/);
      ytId = match ? match[1] : '';
    } else {
      const match = url.match(/[?&]v=([a-zA-Z0-9_-]+)/);
      ytId = match ? match[1] : '';
    }
    return {
      provider: 'youtube',
      url: `https://www.youtube.com/embed/${ytId}`
    };
  }

  if (url.includes('snapchat.com')) {
    return {
      provider: 'snapchat',
      url: url
    };
  }

  if (url.includes('tiktok.com')) {
    return {
      provider: 'tiktok',
      url: url
    };
  }

  return {
    provider: 'external',
    url: url
  };
};

const refereeVideos: Record<string, string> = {
  voleibol: 'https://youtu.be/nux66lVl7rc?si=6ekZjI6pYMvWYw-v',
  futbol: 'https://youtu.be/LnKRjAEQAtw?si=7oKiyWON_HwtM5x0',
  baloncesto: 'https://youtu.be/a6HTWadh0AY?si=vjgiU4o5Gcxcc73Y'
};

interface RuleSection {
  titulo: string;
  detalles: string[];
  alert?: string;
}

const disciplineRules: Record<string, RuleSection[]> = {
  futbol: [
    {
      titulo: "1. Conceptos Básicos",
      detalles: [
        "Objetivo: Introducir el balón dentro de la portería contraria por debajo del travesaño y entre los postes.",
        "Equipos: Se enfrentan dos equipos de 11 jugadores en cancha (categorías infantiles reducen este número).",
        "Portero (Guardameta): Único autorizado para usar manos/brazos, limitándose estrictamente a su propia área penal (16.5m x 40.3m). Fuera de ella rige como jugador de campo.",
        "Jugadores de Campo: Utilizan pies, cabeza y tronco. Tienen prohibido tocar el balón con manos/brazos voluntariamente.",
        "Duración: Oficialmente dos tiempos de 45 minutos (infantiles se reduce a 20, 25 o 30 minutos por tiempo)."
      ]
    },
    {
      titulo: "2. El Fuera de Juego (Offside)",
      detalles: [
        "Definición: Evita que un atacante espere el balón solo frente al arquero rival (asegura juego limpio).",
        "Condiciones (simultáneas en el momento del pase):",
        "a) El jugador está en la mitad de campo rival.",
        "b) El jugador está más cerca de la línea de meta rival que el balón.",
        "c) Hay menos de dos oponentes (incluyendo portero) entre él y la línea de meta.",
        "Regla del Momento del Pase: Lo que cuenta es la posición en el instante exacto en que se realiza el pase (golpeo del compañero), no cuando se recibe el balón."
      ],
      alert: "Si el atacante corre y supera a los defensas después de que se hace el pase, la jugada es completamente válida."
    },
    {
      titulo: "3. Infracciones, Faltas y Sanciones",
      detalles: [
        "Faltas Comunes: Patear, tropezar, empujar, sujetar rivales, o tocar el balón deliberadamente con la mano.",
        "Tarjeta Amarilla 🟨: Advertencia formal por faltas graves o conducta antideportiva.",
        "Tarjeta Roja 🟥: Expulsión del partido por faltas extremadamente graves o acumular dos amarillas. El jugador expulsado no puede ser reemplazado (el equipo juega con uno menos).",
        "Tiro Libre Directo: Se concede por faltas de contacto físico o manos. Se puede rematar directamente al arco para anotar gol.",
        "Tiro Libre Indirecto: Se concede por faltas técnicas o del portero. Para que un gol sea válido, el balón debe ser tocado por otro jugador antes de entrar al arco."
      ]
    },
    {
      titulo: "4. Reanudación del Juego",
      detalles: [
        "Saque de Banda: Con las dos manos, por encima de la cabeza y manteniendo ambos pies apoyados en el suelo.",
        "Saque de Meta: El portero o defensor patea el balón detenido desde el área de meta tras salida por línea de fondo del rival.",
        "Saque de Esquina (Córner): Se patea desde la esquina tras salida por línea de fondo del equipo defensor.",
        "Penalti (Tiro Penal): Se sanciona por falta directa dentro del área del defensor. Se cobra desde el punto penal (11 metros). El portero debe tener al menos una parte de un pie sobre la línea de gol hasta el golpeo."
      ]
    },
    {
      titulo: "5. Reglas Especiales para el Portero",
      detalles: [
        "La regla de la cesión (pase atrás): Si un compañero le pasa el balón con los pies o saque de banda de forma voluntaria, el portero NO puede tomarlo con las manos. Debe jugarlo con los pies. Si lo toma con las manos, se sanciona tiro libre indirecto dentro del área.",
        "La regla de los 6 segundos: Una vez controlado el balón con las manos, el portero tiene un máximo de 6 segundos para ponerlo nuevamente en juego."
      ]
    }
  ],
  voleibol: [
    {
      titulo: "1. Conceptos Básicos",
      detalles: [
        "Equipos: Se enfrentan dos equipos con 6 jugadores en cancha cada uno, más suplentes.",
        "Objetivo: Pasar el balón por encima de la red para que toque el suelo del campo contrario, evitando que toque el propio.",
        "Sets y Puntuación: Se juega al mejor de 5 sets. Los primeros 4 sets se juegan a 25 puntos. El 5º set (si hay empate 2-2) se juega a 15 puntos. Siempre debe ganarse por una diferencia mínima de 2 puntos."
      ]
    },
    {
      titulo: "2. Toques y Contacto con el Balón",
      detalles: [
        "Toques permitidos: Máximo de 3 toques por equipo antes de enviar el balón al campo contrario (la secuencia típica es Recepción -> Colocación -> Remate).",
        "Contacto consecutivo: Un jugador no puede tocar el balón dos veces seguidas (excepto tras el toque de bloqueo).",
        "Retención: El balón debe ser golpeado, no retenido, sujetado ni empujado en ningún momento."
      ]
    },
    {
      titulo: "3. El Saque y la Rotación",
      detalles: [
        "El Saque: Inicia cada punto golpeando el balón desde atrás de la línea de fondo por encima de la red. Puede ser saque bajo, flotante o en salto.",
        "Rotación Obligatoria: Cuando el equipo receptor gana el punto y recupera el derecho al saque, todos sus integrantes deben rotar una posición en sentido horario (1 -> 6 -> 5 -> 4 -> 3 -> 2). Esto garantiza que todos pasen por todas las posiciones."
      ]
    },
    {
      titulo: "4. El Líbero (Especialista Defensivo)",
      detalles: [
        "Uniforme: Viste una camiseta de un color diferente al resto del equipo.",
        "Reglas Especiales:",
        "- Solo puede jugar en posiciones defensivas (zona de atrás).",
        "- No puede rematar el balón por encima del borde superior de la red.",
        "- No puede realizar saques (en la mayoría de las competencias oficiales).",
        "- Puede entrar y salir del campo sin límite de cambios y sin avisar a los árbitros."
      ]
    },
    {
      titulo: "5. Dimensiones y Faltas Comunes",
      detalles: [
        "Cancha: Rectángulo de 18 metros de largo por 9 metros de ancho. Dividido por la red en dos campos de 9x9m.",
        "Altura de la red: 2.43 metros para hombres y 2.24 metros para mujeres.",
        "Línea de ataque: Situada a 3 metros de la red por lado.",
        "Faltas más comunes: Tocar la red durante el juego, invasión completa de la línea central al campo rival, hacer doble toque, retener el balón o pisar la línea de fondo al sacar."
      ]
    }
  ],
  baloncesto: [
    {
      titulo: "1. Conceptos Básicos",
      detalles: [
        "Equipos: Dos equipos de 5 jugadores en cancha cada uno, con un máximo de 12 jugadores en la plantilla.",
        "Objetivo: Anotar introduciendo el balón en la canasta del oponente e impedir que el rival anote en la propia.",
        "Inicio: Comienza con un salto entre dos jugadores rivales en el círculo central de la cancha.",
        "Avance del balón: El balón solo se puede mover driblando (botando contra el suelo con una mano) o pasándolo a un compañero."
      ]
    },
    {
      titulo: "2. Medidas y Equipamiento",
      detalles: [
        "Cancha: Rectángulo que mide oficialmente 28 metros de largo por 15 metros de ancho.",
        "Canastas: El aro mide 18 pulgadas (45 cm) de diámetro y está ubicado a una altura de 10 pies (3.05 metros) del suelo.",
        "Línea de tiros libres: Ubicada a 15 pies (4.6 metros) del tablero.",
        "Balones por categoría: Talla 5 (infantiles, 70 cm), Talla 6 (femenino, 72 cm), Talla 7 (masculino, 75 cm)."
      ]
    },
    {
      titulo: "3. Tiempos y Puntuación",
      detalles: [
        "Duración: Puede jugarse en 2 mitades (15-20 minutos cada una) o 4 cuartos (8-12 minutos cada uno).",
        "Prórroga: Si el partido termina empatado, se juegan prórrogas de 3 a 5 minutos hasta que haya un ganador.",
        "Puntuación:",
        "- Tiro Libre: 1 punto.",
        "- Canasta de Campo (dentro de la línea de tres): 2 puntos.",
        "- Canasta de Tres Puntos (detrás de la línea de tres): 3 puntos (si se pisa la línea al lanzar, vale 2 puntos)."
      ]
    },
    {
      titulo: "4. Faltas Personales",
      detalles: [
        "Definición: Se pita falta cuando un jugador realiza un contacto físico ilegal que le otorga una ventaja indebida.",
        "Faltas Comunes:",
        "1. Alcanzar (Reach-in): Golpear el brazo o muñeca del atacante al intentar robar el balón.",
        "2. Sujeción (Holding): Usar las manos o brazos para limitar el movimiento del rival.",
        "3. Bloqueo (Blocking): Usar el cuerpo para interponerse en la trayectoria del rival sin estar posicionado.",
        "4. Carga (Charging): El atacante choca contra un defensor que ya había establecido su posición en el suelo.",
        "5. Empuje (Pushing): Extender los brazos con fuerza para desplazar al oponente.",
        "6. Pantalla ilegal: Moverse al realizar una pantalla para chocar con el defensor sin estar estático."
      ]
    },
    {
      titulo: "5. Violaciones e Infracciones de Tiempo",
      detalles: [
        "Violaciones del juego: Salirse de los límites de la cancha, caminar (dar más de dos pasos sin botar), doble regate (volver a botar tras detener el bote con dos manos).",
        "Reglas de Tiempo (Infracciones):",
        "- 3 segundos: Un atacante no puede permanecer más de 3 segundos seguidos dentro de la llave (zona restringida) rival.",
        "- 5 segundos: Límite para sacar de banda o pasar el balón bajo marcación estrecha.",
        "- 8 segundos: Tiempo máximo para que el equipo cruce el balón desde su zona defensiva a la mitad de cancha ofensiva.",
        "- 24 segundos (Reloj de tiro): Tiempo total de posesión para lanzar al aro (debe tocar el aro o entrar)."
      ]
    }
  ]
};

export const DisciplineDetail = () => {
  const { id } = useParams<{ id: string }>();
  const [selectedCategoryIdx, setSelectedCategoryIdx] = useState<number>(0);
  const [activeTab, setActiveTab] = useState<'resumen' | 'macro' | 'matriz' | 'reglas'>('resumen');
  const [selectedWeekIdx, setSelectedWeekIdx] = useState<number>(0);
  const [activeVideoUrl, setActiveVideoUrl] = useState<string | null>(null);
  
  const { data: discipline, isLoading } = useQuery({
    queryKey: ['discipline', id],
    queryFn: () => DisciplineUseCases.getDiscipline(id!)
  });

  if (isLoading) return <div className="p-8 text-center animate-pulse text-brand-blue dark:text-brand-green font-semibold">Cargando...</div>;
  if (!discipline) return <div className="p-8 text-center text-red-500 font-semibold">Disciplina no encontrada</div>;

  const category = discipline.categorias?.[selectedCategoryIdx];
  const macro = category?.macrociclos?.[0];
  const semanas = macro?.semanas;

  // Selected week data
  const currentWeek: SemanaData | undefined = semanas?.[selectedWeekIdx];

  const getWeekBg = (type: string) => {
    return type.toLowerCase() === 'r' 
      ? 'bg-amber-100 dark:bg-amber-950/40 text-amber-600 dark:text-amber-400' 
      : 'bg-blue-100 dark:bg-blue-950/40 text-blue-600 dark:text-blue-400';
  };

  const videoInfo = activeVideoUrl ? getEmbedInfo(activeVideoUrl) : { provider: 'none', url: '' };

  return (
    <div className="space-y-6 pb-16 max-w-6xl mx-auto px-2 md:px-4 animate-in fade-in duration-500 relative">
      <Link to="/" className="inline-flex items-center text-brand-blue dark:text-brand-green hover:underline font-medium text-sm transition-all">
        <ArrowLeft className="w-4 h-4 mr-2" /> Volver a Disciplinas
      </Link>
      
      {/* Category Selector (if multiple exist) */}
      {discipline.categorias && discipline.categorias.length > 1 && (
        <div className="flex gap-2 p-1.5 bg-slate-100 dark:bg-slate-800/40 rounded-2xl w-fit max-w-full overflow-x-auto scrollbar-none border border-slate-200/45 dark:border-slate-700/45 shadow-sm shrink-0">
          {discipline.categorias.map((cat, idx) => (
            <button
              key={cat.id}
              onClick={() => {
                setSelectedCategoryIdx(idx);
                setSelectedWeekIdx(0); // Reset to week 1 to prevent indexing errors
              }}
              className={cn(
                "px-5 py-2.5 rounded-xl text-xs md:text-sm font-extrabold transition-all duration-200 cursor-pointer active:scale-95 whitespace-nowrap",
                selectedCategoryIdx === idx
                  ? "bg-[#003265] text-white shadow-md dark:bg-brand-green dark:text-slate-900"
                  : "text-slate-600 dark:text-slate-400 hover:text-slate-800 dark:hover:text-slate-200"
              )}
            >
              {cat.nombre}
            </button>
          ))}
        </div>
      )}
      
      {/* Header Card */}
      <div className="p-6 md:p-8 bg-gradient-to-r from-[#002d5a] to-[#001832] dark:from-[#001d3d] dark:to-[#001122] text-white rounded-3xl shadow-lg relative overflow-hidden">
        {/* Cover Image with Fade Effect */}
        <div className="absolute right-0 top-1/2 -translate-y-1/2 w-full md:w-2/3 h-full opacity-20 pointer-events-none select-none flex items-center justify-end">
          <img 
            src="/logo2.jpg" 
            alt="" 
            className="h-full w-auto object-contain object-right"
          />
          {/* Fade mask matching the card background */}
          <div className="absolute inset-0 bg-gradient-to-r from-[#002d5a] via-[#002d5a]/20 to-transparent dark:from-[#001d3d] dark:via-[#001d3d]/20" />
        </div>
        
        <div className="relative z-10 space-y-4">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <span className="px-3 py-1 bg-white/10 rounded-full text-xs font-semibold uppercase tracking-wider">
              Planificación Profesional
            </span>
            {refereeVideos[id!] && (
              <button
                onClick={() => setActiveVideoUrl(refereeVideos[id!])}
                className="inline-flex items-center gap-2 px-4 py-2 bg-brand-green hover:bg-brand-green/90 text-slate-900 rounded-2xl text-xs font-extrabold hover:scale-[1.02] active:scale-95 transition-all shadow-md shadow-brand-green/10 cursor-pointer"
              >
                <Play className="w-3.5 h-3.5 fill-current text-slate-900" />
                Ver Señales de Arbitraje
              </button>
            )}
          </div>
          <div>
            <h1 className="text-3xl md:text-5xl font-extrabold tracking-tight mt-1">{discipline.nombre}</h1>
            <p className="text-slate-300 text-sm md:text-base mt-2 max-w-2xl leading-relaxed">{discipline.descripcion}</p>
          </div>
        </div>
      </div>

      {semanas && semanas.length > 0 ? (
        <div className="space-y-6">
          {/* Navigation Tabs */}
          <div className="flex border-b border-slate-200 dark:border-slate-800 overflow-x-auto scrollbar-none gap-2">
            {(['resumen', 'macro', 'matriz', 'reglas'] as const).map((tab) => (
              <button
                key={tab}
                onClick={() => setActiveTab(tab)}
                className={cn(
                  "px-5 py-3 font-semibold text-sm capitalize border-b-2 transition-all whitespace-nowrap",
                  activeTab === tab 
                    ? "border-brand-blue text-brand-blue dark:border-brand-green dark:text-brand-green" 
                    : "border-transparent text-slate-500 hover:text-slate-800 dark:hover:text-slate-200"
                )}
              >
                {tab === 'resumen' && 'Resumen General'}
                {tab === 'macro' && 'Detalle Semanal (Micro)'}
                {tab === 'matriz' && 'Matriz Completa'}
                {tab === 'reglas' && 'Reglamento'}
              </button>
            ))}
          </div>

          {/* TAB 1: RESUMEN GENERAL */}
          {activeTab === 'resumen' && (
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
              <div className="md:col-span-2 space-y-6">
                <Card>
                  <h3 className="text-lg font-bold text-slate-800 dark:text-white flex items-center gap-2 mb-4">
                    <Target className="w-5 h-5 text-red-500" /> Objetivo General del Macrociclo
                  </h3>
                  <p className="text-slate-600 dark:text-slate-300 leading-relaxed text-sm md:text-base">
                    {macro?.objetivos?.[0]}
                  </p>
                </Card>

                <div className="grid grid-cols-1 sm:grid-cols-2 gap-6">
                  <Card>
                    <h4 className="font-bold text-slate-800 dark:text-white text-sm mb-3">Metodología de Trabajo</h4>
                    <p className="text-slate-500 dark:text-slate-400 text-sm leading-relaxed">{macro?.metodologia}</p>
                  </Card>
                  <Card>
                    <h4 className="font-bold text-slate-800 dark:text-white text-sm mb-3">Observaciones Formativas</h4>
                    <p className="text-slate-500 dark:text-slate-400 text-sm leading-relaxed">{macro?.observaciones}</p>
                  </Card>
                </div>
              </div>

              <div className="space-y-6">
                <Card className="bg-slate-50 dark:bg-slate-800/40 border border-slate-100 dark:border-slate-700/50">
                  <h3 className="text-lg font-bold text-slate-800 dark:text-white mb-4">Ficha Técnica</h3>
                  <div className="space-y-4 text-sm">
                    <div className="flex justify-between items-center py-2 border-b border-slate-200/60 dark:border-slate-700/60">
                      <span className="text-slate-500">Periodo</span>
                      <span className="font-semibold text-slate-800 dark:text-white uppercase">{macro?.periodo || 'Preparatorio'}</span>
                    </div>
                    <div className="flex justify-between items-center py-2 border-b border-slate-200/60 dark:border-slate-700/60">
                      <span className="text-slate-500">Duración</span>
                      <span className="font-semibold text-slate-800 dark:text-white">{macro?.duracion}</span>
                    </div>
                    <div className="flex justify-between items-center py-2 border-b border-slate-200/60 dark:border-slate-700/60">
                      <span className="text-slate-500">Frecuencia Semanal</span>
                      <span className="font-semibold text-slate-800 dark:text-white">3 Sesiones (L, M, V)</span>
                    </div>
                    <div className="flex justify-between items-center py-2">
                      <span className="text-slate-500">Volumen Semanal</span>
                      <span className="font-semibold text-slate-800 dark:text-white">180 minutos por micro</span>
                    </div>
                  </div>
                </Card>
              </div>
            </div>
          )}

          {/* TAB 2: DETALLE SEMANAL (MICRO) */}
          {activeTab === 'macro' && currentWeek && (
            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
              {/* Week Selector Bar */}
              <div className="lg:col-span-3 flex items-center gap-3 overflow-x-auto py-2 scrollbar-none">
                <span className="text-xs font-bold text-slate-400 uppercase tracking-wider shrink-0">Semana:</span>
                {semanas.map((sem, idx) => (
                  <button
                    key={sem.semana}
                    onClick={() => setSelectedWeekIdx(idx)}
                    className={cn(
                      "w-10 h-10 rounded-xl font-bold text-sm shrink-0 transition-all active:scale-95 border",
                      selectedWeekIdx === idx
                        ? "bg-brand-blue text-white border-brand-blue dark:bg-brand-green dark:text-slate-900 dark:border-brand-green shadow-md"
                        : "bg-white dark:bg-slate-800 text-slate-600 dark:text-slate-400 border-slate-200 dark:border-slate-700 hover:bg-slate-100 dark:hover:bg-slate-700"
                    )}
                  >
                    {sem.semana}
                  </button>
                ))}
              </div>

              {/* Weekly info and dosage card */}
              <div className="lg:col-span-2 space-y-6">
                <Card>
                  <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 border-b border-slate-100 dark:border-slate-700 pb-4 mb-6">
                    <div>
                      <span className="text-xs font-semibold text-slate-400 uppercase tracking-wider">Detalles de la Carga</span>
                      <h3 className="text-xl font-extrabold text-slate-800 dark:text-white flex items-center gap-2 mt-1">
                        Semana {currentWeek.semana} — {currentWeek.mes}
                      </h3>
                      <p className="text-xs text-slate-400 dark:text-slate-500 mt-1">Fechas: {currentWeek.fechas}</p>
                    </div>
                    <div className="flex gap-2">
                      <span className="px-3 py-1 bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 rounded-full text-xs font-semibold uppercase">
                        {currentWeek.etapa}
                      </span>
                      <span className={cn("px-3 py-1 rounded-full text-xs font-semibold uppercase", getWeekBg(currentWeek.microcicloTipo))}>
                        Microciclo: {currentWeek.microcicloTipo}
                      </span>
                    </div>
                  </div>

                  {/* Dosificación progress bars */}
                  <h4 className="font-bold text-slate-800 dark:text-white mb-4 flex items-center gap-2">
                    <BarChart2 className="w-5 h-5 text-brand-blue dark:text-brand-green" /> Distribución de Tiempos y Cargas
                  </h4>
                  <div className="space-y-4">
                    {Object.entries(currentWeek.dosificacion).map(([key, value]) => {
                      const percentVal = value.percent * 100;
                      const minutesVal = value.minutos;
                      if (percentVal === 0) return null;

                      let colorClass = "bg-blue-500";
                      let bgClass = "bg-blue-50 dark:bg-blue-950/20";
                      if (key === 'tecnica') { colorClass = "bg-emerald-500"; bgClass = "bg-emerald-50 dark:bg-emerald-950/20"; }
                      if (key === 'tactica') { colorClass = "bg-red-500"; bgClass = "bg-red-50 dark:bg-red-950/20"; }
                      if (key === 'psicologica') { colorClass = "bg-orange-500"; bgClass = "bg-orange-50 dark:bg-orange-950/20"; }
                      if (key === 'teorica') { colorClass = "bg-purple-500"; bgClass = "bg-purple-50 dark:bg-purple-950/20"; }

                      return (
                        <div key={key} className={cn("p-4 rounded-2xl border border-transparent hover:border-slate-200 dark:hover:border-slate-700 transition-all", bgClass)}>
                          <div className="flex justify-between text-xs md:text-sm font-semibold text-slate-700 dark:text-slate-200 capitalize mb-2">
                            <span>Preparación {key === 'tecnica' ? 'Técnica' : key === 'tactica' ? 'Táctica' : key === 'psicologica' ? 'Psicológica' : key === 'teorica' ? 'Teórica' : 'Física'}</span>
                            <span>{percentVal.toFixed(0)}% ({minutesVal.toFixed(0)} min)</span>
                          </div>
                          <div className="w-full bg-slate-200 dark:bg-slate-700 h-2.5 rounded-full overflow-hidden">
                            <div className={cn("h-full rounded-full transition-all duration-500", colorClass)} style={{ width: `${percentVal}%` }} />
                          </div>
                        </div>
                      );
                    })}
                  </div>
                </Card>
              </div>

              {/* L-M-V Calendar sessions contents */}
              <div className="space-y-6">
                <Card className="border border-slate-100 dark:border-slate-700/50 bg-slate-50/50 dark:bg-slate-900/30">
                  <h3 className="text-lg font-bold text-slate-800 dark:text-white mb-4 flex items-center gap-2">
                    <CalendarDays className="w-5 h-5 text-brand-green" /> Distribución por Días
                  </h3>
                  
                  <div className="space-y-6">
                    {(['L', 'M', 'V'] as const).map((dia) => {
                      const components = currentWeek.microcicloSesiones[dia];
                      const diaNombre = dia === 'L' ? 'Lunes' : dia === 'M' ? 'Martes' : 'Viernes';
                      
                      return (
                        <div key={dia} className="bg-white dark:bg-slate-800 p-5 rounded-2xl shadow-sm border border-slate-100 dark:border-slate-700">
                          <h4 className="text-sm font-bold text-slate-800 dark:text-white flex items-center gap-2 mb-4 border-b border-slate-100 dark:border-slate-700 pb-2">
                            <CheckCircle2 className="w-4 h-4 text-brand-green" /> Sesión {diaNombre}
                          </h4>
                          {components.length === 0 ? (
                            <p className="text-xs text-slate-400 italic">Sin actividades asignadas.</p>
                          ) : (
                            <div className="space-y-4">
                              {components.map((comp, idx) => {
                                const hasActs = comp.actividades && comp.actividades.length > 0;
                                return (
                                  <div key={idx} className="space-y-2">
                                    <span className={cn(
                                      "inline-block px-2.5 py-1 rounded-lg text-xs font-bold",
                                      hasActs 
                                        ? "bg-brand-blue/10 text-brand-blue dark:bg-brand-green/10 dark:text-brand-green" 
                                        : "bg-slate-100 text-slate-500 dark:bg-slate-900/50 dark:text-slate-400"
                                    )}>
                                      {comp.nombre}
                                    </span>
                                    {hasActs && (
                                      <ul className="pl-2 space-y-2 border-l-2 border-slate-100 dark:border-slate-800 ml-2 mt-1">
                                        {comp.actividades.map((act, i) => (
                                          <li key={i} className="text-xs text-slate-600 dark:text-slate-300 flex flex-col gap-1.5 p-2.5 bg-slate-50/50 dark:bg-slate-900/20 rounded-lg border border-slate-100/50 dark:border-slate-800/50">
                                            <span className="whitespace-pre-line">{act.descripcion}</span>
                                            {act.videoUrl && (
                                              <button
                                                onClick={() => setActiveVideoUrl(act.videoUrl)}
                                                className="self-start inline-flex items-center gap-1.5 text-2xs font-semibold text-brand-blue dark:text-brand-green hover:underline cursor-pointer mt-1"
                                              >
                                                <Play className="w-3.5 h-3.5 fill-current" /> Reproducir Video Demo
                                              </button>
                                            )}
                                          </li>
                                        ))}
                                      </ul>
                                    )}
                                  </div>
                                );
                              })}
                            </div>
                          )}
                        </div>
                      );
                    })}
                  </div>
                </Card>
              </div>
            </div>
          )}

          {/* TAB 3: MATRIZ COMPLETA */}
          {activeTab === 'matriz' && (
            <>
              {/* Responsive Cards for Mobile */}
              <div className="block md:hidden space-y-4">
                {semanas.map((sem, idx) => (
                  <div 
                    key={sem.semana}
                    onClick={() => {
                      setSelectedWeekIdx(idx);
                      setActiveTab('macro');
                    }}
                    className="bg-white dark:bg-slate-900 p-5 rounded-2xl border border-slate-100 dark:border-slate-800 shadow-sm space-y-3 cursor-pointer hover:border-slate-200 dark:hover:border-slate-700 transition-all active:scale-[0.98]"
                  >
                    <div className="flex justify-between items-center border-b border-slate-100 dark:border-slate-800 pb-2">
                      <span className="font-extrabold text-brand-blue dark:text-brand-green text-sm">
                        Semana {sem.semana}
                      </span>
                      <span className={cn("px-2.5 py-0.5 rounded-full text-2xs font-bold", getWeekBg(sem.microcicloTipo))}>
                        Micro: {sem.microcicloTipo}
                      </span>
                    </div>
                    <div className="grid grid-cols-2 gap-x-4 gap-y-2 text-xs text-slate-500 dark:text-slate-400">
                      <div>
                        <span className="font-semibold text-slate-400 block text-3xs uppercase tracking-wider mb-0.5">Mes</span>
                        <span className="text-slate-800 dark:text-slate-200 font-medium">{sem.mes}</span>
                      </div>
                      <div>
                        <span className="font-semibold text-slate-400 block text-3xs uppercase tracking-wider mb-0.5">Fechas</span>
                        <span className="text-slate-800 dark:text-slate-200 font-medium whitespace-nowrap">{sem.fechas}</span>
                      </div>
                      <div className="col-span-2">
                        <span className="font-semibold text-slate-400 block text-3xs uppercase tracking-wider mb-0.5">Etapa</span>
                        <span className="text-slate-800 dark:text-slate-200 font-medium">{sem.etapa}</span>
                      </div>
                      <div className="col-span-2">
                        <span className="font-semibold text-slate-400 block text-3xs uppercase tracking-wider mb-0.5">Mesociclo</span>
                        <span className="text-slate-800 dark:text-slate-200 font-medium">{sem.mesociclo}</span>
                      </div>
                      <div>
                        <span className="font-semibold text-slate-400 block text-3xs uppercase tracking-wider mb-0.5">Sesiones</span>
                        <span className="text-slate-800 dark:text-slate-200 font-medium">{sem.sesiones} sesiones</span>
                      </div>
                      <div>
                        <span className="font-semibold text-slate-400 block text-3xs uppercase tracking-wider mb-0.5">Tiempo</span>
                        <span className="text-slate-800 dark:text-slate-200 font-medium">{sem.tiempo} min</span>
                      </div>
                    </div>
                  </div>
                ))}
              </div>

              {/* Desktop Table View */}
              <Card className="hidden md:block overflow-hidden p-0 border border-slate-200 dark:border-slate-800">
                <div className="overflow-x-auto scrollbar-thin">
                  <table className="w-full text-left border-collapse text-xs md:text-sm">
                    <thead>
                      <tr className="bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 font-semibold border-b border-slate-200 dark:border-slate-700">
                        <th className="p-3 whitespace-nowrap sticky left-0 bg-slate-100 dark:bg-slate-800 z-10">Semana</th>
                        <th className="p-3 whitespace-nowrap">Mes</th>
                        <th className="p-3 whitespace-nowrap">Calendario</th>
                        <th className="p-3 whitespace-nowrap">Etapa</th>
                        <th className="p-3 whitespace-nowrap">Mesociclo</th>
                        <th className="p-3 whitespace-nowrap text-center">Tipo</th>
                        <th className="p-3 whitespace-nowrap text-center">Sesiones</th>
                        <th className="p-3 whitespace-nowrap text-center">Tiempo / Micro</th>
                        <th className="p-3 whitespace-nowrap text-center">T. Mesociclo</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-slate-100 dark:divide-slate-800">
                      {semanas.map((sem, idx) => (
                        <tr 
                          key={sem.semana} 
                          onClick={() => {
                            setSelectedWeekIdx(idx);
                            setActiveTab('macro');
                          }}
                          className="hover:bg-slate-50 dark:hover:bg-slate-800/40 cursor-pointer transition-colors"
                        >
                          <td className="p-3 font-bold text-brand-blue dark:text-brand-green sticky left-0 bg-white dark:bg-slate-900 shadow-[2px_0_5px_rgba(0,0,0,0.02)]">
                            Semana {sem.semana}
                          </td>
                          <td className="p-3 text-slate-600 dark:text-slate-300">{sem.mes}</td>
                          <td className="p-3 text-slate-500 dark:text-slate-400 whitespace-nowrap">{sem.fechas}</td>
                          <td className="p-3 text-slate-600 dark:text-slate-300 whitespace-nowrap">{sem.etapa}</td>
                          <td className="p-3 text-slate-600 dark:text-slate-300 whitespace-nowrap">{sem.mesociclo}</td>
                          <td className="p-3 text-center">
                            <span className={cn("px-2 py-0.5 rounded-full text-2xs font-bold", getWeekBg(sem.microcicloTipo))}>
                              {sem.microcicloTipo}
                            </span>
                          </td>
                          <td className="p-3 text-center text-slate-600 dark:text-slate-300">{sem.sesiones}</td>
                          <td className="p-3 text-center text-slate-600 dark:text-slate-300">{sem.tiempo} min</td>
                          <td className="p-3 text-center text-slate-600 dark:text-slate-300">{sem.tiempoMesociclo || '-'}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </Card>
            </>
          )}

          {/* TAB 4: REGLAMENTO */}
          {activeTab === 'reglas' && (
            <div className="space-y-6 animate-in fade-in duration-200">
              <Card className="p-6 border border-slate-200 dark:border-slate-800">
                <h3 className="text-lg font-bold text-slate-800 dark:text-white flex items-center gap-2 mb-2">
                  <BookOpen className="w-5 h-5 text-brand-blue dark:text-brand-green" /> Reglamento Oficial de la Disciplina
                </h3>
                <p className="text-xs text-slate-500 dark:text-slate-400 mb-6">
                  Resumen estructurado de las normas, medidas, infracciones y penalizaciones oficiales de este deporte.
                </p>
                
                <div className="space-y-4">
                  {disciplineRules[id!]?.map((sec, idx) => (
                    <div 
                      key={idx} 
                      className="p-5 rounded-2xl bg-slate-50/50 dark:bg-slate-900/30 border border-slate-100 dark:border-slate-800/80 space-y-3"
                    >
                      <h4 className="font-extrabold text-sm text-slate-800 dark:text-slate-100 flex items-center gap-2">
                        {sec.titulo}
                      </h4>
                      <ul className="space-y-2 text-xs md:text-sm text-slate-600 dark:text-slate-350 list-disc pl-5">
                        {sec.detalles.map((det, i) => (
                          <li key={i} className="leading-relaxed">
                            {det}
                          </li>
                        ))}
                      </ul>
                      {sec.alert && (
                        <div className="mt-3 p-3 bg-blue-50/50 dark:bg-blue-950/20 border border-blue-100/50 dark:border-blue-900/20 rounded-xl text-xs text-blue-600 dark:text-blue-400 leading-relaxed font-medium">
                          <strong>💡 Nota de Juego:</strong> {sec.alert}
                        </div>
                      )}
                    </div>
                  ))}
                  {!disciplineRules[id!] && (
                    <p className="text-slate-500 text-sm italic">Reglamento no disponible para esta disciplina.</p>
                  )}
                </div>
              </Card>
            </div>
          )}
        </div>
      ) : (
        <Card className="text-center py-12 text-slate-500">
          <Calendar className="w-12 h-12 mx-auto text-slate-300 mb-3" />
          <p className="font-semibold text-lg">No hay planificación estructurada</p>
          <p className="text-sm mt-1">Este deporte aún no cuenta con planificaciones académicas cargadas.</p>
        </Card>
      )}

      {/* Video Player Modal */}
      {activeVideoUrl && (
        <div 
          className="fixed inset-0 bg-black/80 flex items-center justify-center z-50 p-4 transition-opacity animate-in fade-in duration-200"
          onClick={() => setActiveVideoUrl(null)}
        >
          <div 
            className="bg-slate-900 w-full max-w-2xl rounded-3xl overflow-hidden shadow-2xl relative border border-slate-800"
            onClick={(e) => e.stopPropagation()}
          >
            {/* Header */}
            <div className="flex justify-between items-center px-6 py-4 border-b border-slate-800 text-white bg-slate-950">
              <span className="font-bold text-sm flex items-center gap-2">
                <Film className="w-4 h-4 text-brand-green" /> Reproductor de Video
              </span>
              <button 
                onClick={() => setActiveVideoUrl(null)}
                className="p-1.5 hover:bg-slate-800 rounded-lg transition-colors text-slate-400 hover:text-white cursor-pointer"
                aria-label="Cerrar reproductor"
              >
                <X className="w-5 h-5" />
              </button>
            </div>
            
            {/* Content */}
            <div className="p-6 bg-slate-900">
              {videoInfo.provider === 'drive' || videoInfo.provider === 'youtube' ? (
                <div className="relative w-full aspect-video bg-black rounded-2xl overflow-hidden shadow-inner border border-slate-800">
                  <iframe 
                    src={videoInfo.url} 
                    className="absolute inset-0 w-full h-full border-0" 
                    allow="autoplay; encrypted-media" 
                    allowFullScreen
                  ></iframe>
                </div>
              ) : (
                <div className="text-center py-8 space-y-5">
                  <div className="w-16 h-16 bg-slate-800/80 rounded-2xl flex items-center justify-center mx-auto border border-slate-700/50">
                    <Film className="w-8 h-8 text-brand-blue dark:text-brand-green" />
                  </div>
                  <div className="space-y-2">
                    <h3 className="text-lg font-bold text-white capitalize">Plataforma Externa ({videoInfo.provider})</h3>
                    <p className="text-sm text-slate-400 max-w-md mx-auto leading-relaxed">
                      Esta plataforma no permite la reproducción integrada directa dentro de la aplicación debido a sus políticas de seguridad y protección de marcos.
                    </p>
                  </div>
                  <a 
                    href={videoInfo.url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className={cn(
                      "inline-flex items-center gap-2 px-6 py-3 rounded-xl font-bold text-sm transition-all active:scale-95 shadow-md",
                      videoInfo.provider === 'tiktok' 
                        ? "bg-slate-950 text-white hover:bg-black border border-slate-800 hover:border-slate-750" 
                        : videoInfo.provider === 'snapchat'
                        ? "bg-yellow-400 text-slate-900 hover:bg-yellow-300 font-bold"
                        : "bg-brand-blue text-white hover:bg-blue-600 dark:bg-brand-green dark:text-slate-900 dark:hover:bg-green-500"
                    )}
                  >
                    Abrir Video en {videoInfo.provider === 'tiktok' ? 'TikTok 📱' : videoInfo.provider === 'snapchat' ? 'Snapchat 👻' : 'Nueva Pestaña 🔗'}
                  </a>
                </div>
              )}
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
