import js from '@eslint/js';
import globals from 'globals';
import prettier from 'eslint-config-prettier';

export default [
  {
    ignores: [
      '**/node_modules/**',
      '**/dist/**',
      '**/coverage/**',
      '**/package-lock.json',
      'src/js/utils/chart.js',
      'src/js/utils/chart.umd.min.js.map',
    ],
  },
  {
    files: ['src/**/*.js', 'tests/**/*.js'],
    languageOptions: {
      ecmaVersion: 'latest',
      sourceType: 'module',
      globals: {
        ...globals.browser,
        ...globals.node,
        Chart: 'readonly',
      },
    },
    rules: {
      ...js.configs.recommended.rules,
    },
  },
  prettier,
];
