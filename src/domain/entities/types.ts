export interface DosificacionItem {
  percent: number;
  minutos: number;
}

export interface Dosificacion {
  fisica: DosificacionItem;
  tecnica: DosificacionItem;
  tactica: DosificacionItem;
  psicologica: DosificacionItem;
  teorica: DosificacionItem;
}

export interface MesocicloDetalle {
  fisica: Record<string, DosificacionItem>;
  tecnica: Record<string, DosificacionItem>;
  tactica: Record<string, DosificacionItem>;
  psicologica: Record<string, DosificacionItem>;
  teorica: Record<string, DosificacionItem>;
}

export interface ActividadItem {
  descripcion: string;
  videoUrl: string;
  videoId: string;
}

export interface SesionComponente {
  nombre: string;
  actividades: ActividadItem[];
}

export interface SemanaData {
  semana: number;
  etapa: string;
  mesociclo: string;
  mes: string;
  microcicloTipo: string;
  fechas: string;
  sesiones: number;
  tiempo: number;
  tiempoMesociclo: string;
  dosificacion: Dosificacion;
  mesocicloDetalle: MesocicloDetalle;
  microcicloSesiones: {
    L: SesionComponente[];
    M: SesionComponente[];
    V: SesionComponente[];
  };
}

export interface Microciclo {
  id: string;
  titulo: string;
  descripcion: string;
  objetivos: string[];
  duracion: string;
  metodologia: string;
  observaciones: string;
}

export interface Mesociclo {
  id: string;
  titulo: string;
  descripcion: string;
  objetivos: string[];
  duracion: string;
  metodologia: string;
  observaciones: string;
  microciclos: Microciclo[];
}

export interface Macrociclo {
  id: string;
  titulo: string;
  descripcion: string;
  objetivos: string[];
  duracion: string;
  metodologia: string;
  observaciones: string;
  semanas?: SemanaData[];
  mesociclos: Mesociclo[];
  periodo?: string;
}

export interface Categoria {
  id: string;
  nombre: string;
  macrociclos: Macrociclo[];
}

export interface Categoria {
  id: string;
  nombre: string;
  macrociclos: Macrociclo[];
}

export interface Disciplina {
  id: string;
  nombre: string;
  descripcion: string;
  categorias: Categoria[];
}
