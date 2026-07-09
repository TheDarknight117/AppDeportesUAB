import { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import { Search } from 'lucide-react';
import { DisciplineUseCases } from '../../application/useCases/DisciplineUseCases';
import { Card } from '../../shared/components/ui/Card';
import { Link } from 'react-router';

export const GlobalSearch = () => {
  const [searchTerm, setSearchTerm] = useState('');
  
  const { data: results, isLoading } = useQuery({
    queryKey: ['search', searchTerm],
    queryFn: () => DisciplineUseCases.search(searchTerm),
    enabled: searchTerm.length >= 2
  });

  return (
    <div className="space-y-6 animate-in fade-in duration-500">
      <div>
        <h1 className="text-3xl font-bold text-slate-900 dark:text-white">Búsqueda Global</h1>
        <p className="text-slate-500 dark:text-slate-400 mt-2">Encuentra disciplinas, categorías o ciclos específicos.</p>
      </div>

      <div className="relative">
        <Search className="absolute left-4 top-1/2 -translate-y-1/2 text-slate-400 w-5 h-5" />
        <input 
          type="text" 
          placeholder="Ej: Baloncesto, Ajuste, Resistencia..."
          className="w-full pl-12 pr-4 py-4 rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-800 text-slate-900 dark:text-white focus:ring-2 focus:ring-brand-blue outline-none transition-all shadow-sm"
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
        />
      </div>

      {isLoading && <div className="text-center text-slate-500 mt-8 animate-pulse">Buscando...</div>}

      {results && !isLoading && searchTerm.length >= 2 && (
        <div className="space-y-8 mt-8">
          {Object.entries(results).map(([key, items]: [string, any[]]) => {
            if (items.length === 0) return null;
            return (
              <div key={key}>
                <h3 className="text-xl font-bold text-slate-800 dark:text-slate-200 capitalize mb-4">{key} ({items.length})</h3>
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                  {items.map((item, idx) => (
                    <Card key={idx} className="p-5 border-l-4 border-brand-blue dark:border-brand-green hover:shadow-md transition-shadow">
                      <h4 className="font-bold text-slate-900 dark:text-white">{item.nombre || item.titulo}</h4>
                      {item.descripcion && <p className="text-sm text-slate-500 dark:text-slate-400 mt-2 line-clamp-2">{item.descripcion}</p>}
                      <div className="mt-3 flex justify-between items-center">
                        <span className="inline-block px-2 py-1 bg-slate-100 dark:bg-slate-700 rounded text-xs font-medium text-slate-600 dark:text-slate-300 capitalize">
                          {item.type}
                        </span>
                        {item.disciplineId && (
                           <Link to={`/disciplinas/${item.disciplineId}`} className="text-xs text-brand-blue dark:text-brand-green hover:underline">Ver Disciplina</Link>
                        )}
                      </div>
                    </Card>
                  ))}
                </div>
              </div>
            );
          })}
          
          {Object.values(results).every(arr => arr.length === 0) && (
            <div className="text-center text-slate-500 mt-8 p-8 bg-slate-50 dark:bg-slate-800/50 rounded-xl">
              No se encontraron resultados para "{searchTerm}"
            </div>
          )}
        </div>
      )}
      
      {searchTerm.length > 0 && searchTerm.length < 2 && (
        <div className="text-center text-slate-500 mt-8">Escribe al menos 2 caracteres para buscar.</div>
      )}
    </div>
  );
};
