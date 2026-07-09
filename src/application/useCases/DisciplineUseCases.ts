import { disciplineRepository } from '../../infrastructure/repositories/DisciplineRepository';

export const DisciplineUseCases = {
  getAllDisciplines: () => disciplineRepository.getDisciplines(),
  getDiscipline: (id: string) => disciplineRepository.getDisciplineById(id),
  search: (query: string) => disciplineRepository.searchAll(query),
  getStats: () => disciplineRepository.getGlobalStats(),
};
