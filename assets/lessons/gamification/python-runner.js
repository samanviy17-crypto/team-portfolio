// Keep student code in a worker so a loop cannot freeze the lesson.
let worker;
const pending = new Map();
let nextId = 0;

function reset(error) {
  worker.terminate();
  worker = undefined;
  for (const { reject } of pending.values()) reject(error);
  pending.clear();
}

export function runPython(code) {
  if (!worker) {
    worker = new Worker(new URL('./python-worker.js', import.meta.url));
    worker.onmessage = ({ data }) => {
      const request = pending.get(data.id);
      pending.delete(data.id);
      if (data.error) request.reject(new Error(data.error));
      else request.resolve(data.output);
    };
    worker.onerror = () => reset(new Error('Could not start browser Python.'));
  }
  return new Promise((resolve, reject) => {
    const id = nextId++;
    const timer = setTimeout(() => reset(new Error('Python timed out. Try again.')), 60000);
    pending.set(id, {
      resolve: (value) => { clearTimeout(timer); resolve(value); },
      reject: (error) => { clearTimeout(timer); reject(error); },
    });
    worker.postMessage({ id, code });
  });
}
