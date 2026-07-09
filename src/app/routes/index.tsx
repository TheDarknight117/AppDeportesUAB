import { BrowserRouter, Routes, Route } from 'react-router';
import { DashboardLayout } from '../../shared/components/layout/DashboardLayout';
import { Home } from '../../presentation/pages/Home';
import { DisciplineDetail } from '../../presentation/pages/DisciplineDetail';
import { GlobalSearch } from '../../presentation/pages/GlobalSearch';

export const AppRouter = () => {
  return (
    <BrowserRouter>
      <DashboardLayout>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/disciplinas/:id" element={<DisciplineDetail />} />
          <Route path="/buscar" element={<GlobalSearch />} />
        </Routes>
      </DashboardLayout>
    </BrowserRouter>
  );
};
