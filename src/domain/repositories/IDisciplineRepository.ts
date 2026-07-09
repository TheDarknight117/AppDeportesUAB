import type { Disciplina } from '../entities/types';

export interface GlobalStats {
  disciplinas: number;
  categorias: number;
  macrociclos: number;
  mesociclos: number;
  microciclos: number;
}

export interface GlobalSearchResult {
  disciplinas: any[];
  categorias: any[];
  macrociclos: any[];
  mesociclos: any[];
  microciclos: any[];
}

export interface IDisciplineRepository {
  getDisciplines(): Promise<Disciplina[]>;
  getDisciplineById(id: string): Promise<Disciplina | undefined>;
  searchAll(query: string): Promise<GlobalSearchResult>;
  getGlobalStats(): Promise<GlobalStats>;
}
