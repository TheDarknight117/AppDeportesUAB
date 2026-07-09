import type { IDisciplineRepository, GlobalStats, GlobalSearchResult } from '../../domain/repositories/IDisciplineRepository';
import type { Disciplina } from '../../domain/entities/types';
import mockData from '../storage/mockData.json';

export class DisciplineRepository implements IDisciplineRepository {
  async getDisciplines(): Promise<Disciplina[]> {
    return Promise.resolve(mockData.disciplinas as Disciplina[]);
  }

  async getDisciplineById(id: string): Promise<Disciplina | undefined> {
    const disciplinas = mockData.disciplinas as Disciplina[];
    return Promise.resolve(disciplinas.find(d => d.id === id));
  }

  async searchAll(query: string): Promise<GlobalSearchResult> {
    const q = query.toLowerCase();
    const results: GlobalSearchResult = {
      disciplinas: [],
      categorias: [],
      macrociclos: [],
      mesociclos: [],
      microciclos: []
    };
    
    if (!q) return Promise.resolve(results);

    mockData.disciplinas.forEach((d: any) => {
      if (d.nombre.toLowerCase().includes(q)) results.disciplinas.push({ ...d, type: 'disciplina' });
      d.categorias?.forEach((c: any) => {
        if (c.nombre.toLowerCase().includes(q)) results.categorias.push({ ...c, disciplineId: d.id, type: 'categoria' });
        c.macrociclos?.forEach((mac: any) => {
          if (mac.titulo.toLowerCase().includes(q)) results.macrociclos.push({ ...mac, categoryId: c.id, type: 'macrociclo' });
          mac.mesociclos?.forEach((mes: any) => {
            if (mes.titulo.toLowerCase().includes(q)) results.mesociclos.push({ ...mes, macroId: mac.id, type: 'mesociclo' });
            mes.microciclos?.forEach((mic: any) => {
              if (mic.titulo.toLowerCase().includes(q)) results.microciclos.push({ ...mic, mesoId: mes.id, type: 'microciclo' });
            });
          });
        });
      });
    });
    return Promise.resolve(results);
  }

  async getGlobalStats(): Promise<GlobalStats> {
    let stats: GlobalStats = { 
      disciplinas: mockData.disciplinas.length, 
      categorias: 0, 
      macrociclos: 0, 
      mesociclos: 0, 
      microciclos: 0 
    };
    
    mockData.disciplinas.forEach((d: any) => {
      stats.categorias += d.categorias?.length || 0;
      d.categorias?.forEach((c: any) => {
        stats.macrociclos += c.macrociclos?.length || 0;
        c.macrociclos?.forEach((mac: any) => {
          stats.mesociclos += mac.mesociclos?.length || 0;
          mac.mesociclos?.forEach((mes: any) => {
            stats.microciclos += mes.microciclos?.length || 0;
          });
        });
      });
    });
    return Promise.resolve(stats);
  }
}

export const disciplineRepository = new DisciplineRepository();
