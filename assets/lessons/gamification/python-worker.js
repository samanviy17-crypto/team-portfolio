/* global loadPyodide */
importScripts('https://cdn.jsdelivr.net/pyodide/v0.29.3/full/pyodide.js');

let runtime;
let queue = Promise.resolve();

self.onmessage = ({ data: { id, code } }) => {
  queue = queue.then(async () => {
    try {
      runtime ??= await loadPyodide();
      await runtime.loadPackagesFromImports(code);
      const output = [];
      runtime.setStdout({ batched: (line) => output.push(line) });
      runtime.setStderr({ batched: (line) => output.push(line) });
      const globals = runtime.toPy({});
      try {
        runtime.runPython(code, { globals });
      } finally {
        globals.destroy();
      }
      self.postMessage({ id, output: output.join('\n') || '[no output]' });
    } catch (error) {
      self.postMessage({ id, error: error.message });
    }
  });
};
