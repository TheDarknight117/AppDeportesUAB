# React + TypeScript + Vite

Esta plantilla proporciona una configuración mínima para usar React con Vite, con HMR (hot module replacement) y algunas reglas de ESLint.

Actualmente están disponibles dos plugins oficiales:

- [@vitejs/plugin-react](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react) (usa Oxc)
- [@vitejs/plugin-react-swc](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react-swc) (usa SWC)

## Compilador de React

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
