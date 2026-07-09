# React + TypeScript + Vite

Esta plantilla proporciona una configuración mínima para usar React con Vite, con HMR (hot module replacement) y algunas reglas de ESLint.

Actualmente están disponibles dos plugins oficiales:

- [@vitejs/plugin-react](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react) (usa Oxc)
- [@vitejs/plugin-react-swc](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react-swc) (usa SWC)

## Compilador de React

## Sobre esta aplicación

`AppDeportesUAB` es una aplicación web progresiva (PWA) construida con React + TypeScript y Vite. Su objetivo principal es gestionar y mostrar contenidos relacionados con actividades deportivas y planificación (fútbol, vóley, básquet y otras disciplinas). Incluye:

- Una interfaz para buscar y ver disciplinas y sesiones (`src/presentation/pages/GlobalSearch.tsx`, `src/presentation/pages/DisciplineDetail.tsx`).
- Repositorios e infraestructura para obtener datos (`src/infrastructure/repositories/DisciplineRepository.ts`).
- Datos de ejemplo y scripts de extracción/inyección en la carpeta `data docs/` (documentos, macros y utilidades en Python).
- Soporte para PWA (iconos, manifest y assets en `public/`).

### Funcionamiento general

- Los datos de las disciplinas se cargan desde `src/infrastructure/storage/mockData.json` durante el desarrollo.
- La aplicación usa rutas y páginas React para navegación, y `react-query`/`zustand` para estado y caching.
- Hay utilidades para extraer y convertir documentos en la carpeta `data docs/` (scripts Python), pensadas para preprocesar contenido offline.

## Requisitos

- Node.js (recomendado >= 18)
- npm o yarn

## Instalación y uso (desarrollo)

1. Instala dependencias:

```bash
npm install
```

2. Ejecuta el servidor de desarrollo (Vite):

```bash
npm run dev
```

3. Abre `http://localhost:5173` (o la URL que muestre Vite) en tu navegador.

## Construir y publicar

Para producir una versión optimizada para producción:

```bash
npm run build
npm run preview
```

`build` compila TypeScript y genera los archivos estáticos de Vite.

## Lint

Para ejecutar ESLint:

```bash
npm run lint
```

## Estructura principal del proyecto

- `src/` — código fuente de la aplicación (componentes, páginas, providers, assets).
- `public/` — archivos estáticos y recursos PWA.
- `data docs/` — documentos y scripts Python de extracción/transformación (contenido grande, .docx, .xlsx, etc.).
- `src/infrastructure/storage/mockData.json` — datos de ejemplo usados por la app.

## Contribuir

Si quieres contribuir, sigue estos pasos:

1. Haz fork del repositorio y crea una rama nueva para tu feature/bugfix.
2. Añade cambios y pruebas si aplica.
3. Abre un pull request con descripción clara del cambio.

Nota: algunos archivos en `data docs/` son binarios o documentos pesados; evita subir versiones temporales o innecesarias.

## Despliegue (opcional)

Puedes desplegar la carpeta `dist/` (generada por `npm run build`) en cualquier hosting estático (GitHub Pages, Netlify, Vercel). Si quieres que lo configure, puedo habilitar GitHub Pages y añadir un `workflow` de GitHub Actions para builds automáticos.

---

Si quieres, adapto el README para añadir capturas, comandos de desarrollo avanzados o instrucciones para ejecutar los scripts Python del directorio `data docs/`.

El compilador de React no está habilitado en esta plantilla por su impacto en el rendimiento de desarrollo y de compilación. Para añadirlo, consulta la documentación: https://react.dev/learn/react-compiler/installation

## Ampliar la configuración de ESLint

Si estás desarrollando una aplicación para producción, recomendamos actualizar la configuración para habilitar reglas de lint que usan información de tipos (type-aware):

```js
export default defineConfig([
  globalIgnores(['dist']),
  {
    files: ['**/*.{ts,tsx}'],
    extends: [
      // Otras configuraciones...

      // Reemplaza tseslint.configs.recommended por esta opción
      tseslint.configs.recommendedTypeChecked,
      // Alternativamente, usa esta para reglas más estrictas
      tseslint.configs.strictTypeChecked,
      // Opcional: reglas estilísticas con comprobación de tipos
      tseslint.configs.stylisticTypeChecked,

      // Otras configuraciones...
    ],
    languageOptions: {
      parserOptions: {
        project: ['./tsconfig.node.json', './tsconfig.app.json'],
        tsconfigRootDir: import.meta.dirname,
      },
      // otras opciones...
    },
  },
])
```

También puedes instalar [eslint-plugin-react-x](https://github.com/Rel1cx/eslint-react/tree/main/packages/plugins/eslint-plugin-react-x) y [eslint-plugin-react-dom](https://github.com/Rel1cx/eslint-react/tree/main/packages/plugins/eslint-plugin-react-dom) para reglas específicas de React:

```js
// eslint.config.js
import reactX from 'eslint-plugin-react-x'
import reactDom from 'eslint-plugin-react-dom'

export default defineConfig([
  globalIgnores(['dist']),
  {
    files: ['**/*.{ts,tsx}'],
    extends: [
      // Otras configuraciones...
      // Habilita reglas de lint para React
      reactX.configs['recommended-typescript'],
      // Habilita reglas de lint para React DOM
      reactDom.configs.recommended,
    ],
    languageOptions: {
      parserOptions: {
        project: ['./tsconfig.node.json', './tsconfig.app.json'],
        tsconfigRootDir: import.meta.dirname,
      },
      // otras opciones...
    },
  },
])
```
