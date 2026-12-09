// Tipagem mínima do require.context do webpack/rspack (usado em productions.ts).
declare const require: {
  context(
    directory: string,
    useSubdirectories: boolean,
    regExp: RegExp,
  ): {
    keys(): string[];
    (id: string): unknown;
  };
};
