import { useParams, Link } from 'react-router';
import { useQuery } from '@tanstack/react-query';
import { useState } from 'react';
import { DisciplineUseCases } from '../../application/useCases/DisciplineUseCases';
import { Card } from '../../shared/components/ui/Card';
import { 
  ArrowLeft, Target, 
  Calendar, BarChart2, CheckCircle2, 
  CalendarDays, Play, X, Film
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

export const DisciplineDetail = () => {
  const { id } = useParams<{ id: string }>();
  const [selectedCategoryIdx, setSelectedCategoryIdx] = useState<number>(0);
  const [activeTab, setActiveTab] = useState<'resumen' | 'macro' | 'matriz'>('resumen');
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
            {(['resumen', 'macro', 'matriz'] as const).map((tab) => (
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
