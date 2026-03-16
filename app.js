const readline = require("readline");

const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout
});

const personas = [];

function preguntar(pregunta) {
  return new Promise((resolve) => {
    rl.question(pregunta, (respuesta) => resolve(respuesta));
  });
}

async function iniciarPrograma() {
  console.log("=== Sistema de Registro de Personas ===");

  while (true) {
    const opcion = await preguntar("\n¿Desea agregar una persona? (si / terminar): ");

    if (opcion.toLowerCase() === "terminar") {
      break;
    }

    const nombre = await preguntar("Ingrese el nombre: ");
    const edad = parseInt(await preguntar("Ingrese la edad: "));
    const nota = parseFloat(await preguntar("Ingrese la nota: "));

    personas.push({
      nombre,
      edad,
      nota
    });

    console.log("Persona agregada correctamente.");
  }

  mostrarResultados();
  rl.close();
}

function mostrarResultados() {

  console.log("\n=== LISTA ORIGINAL ===");

  personas.forEach((p, index) => {
    console.log(`${index + 1}. Nombre: ${p.nombre} | Edad: ${p.edad} | Nota: ${p.nota}`);
  });

  const ordenado = [...personas].sort((a, b) => b.nota - a.nota);

  console.log("\n=== LISTA ORDENADA POR NOTA (mayor a menor) ===");

  ordenado.forEach((p, index) => {
    console.log(`${index + 1}. Nombre: ${p.nombre} | Edad: ${p.edad} | Nota: ${p.nota}`);
  });

  const sumaNotas = personas.reduce((acc, p) => acc + p.nota, 0);
  const promedio = personas.length ? sumaNotas / personas.length : 0;

  console.log(`\nPromedio general de notas: ${promedio.toFixed(2)}`);
}

iniciarPrograma();