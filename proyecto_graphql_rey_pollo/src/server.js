import { ApolloServer } from "@apollo/server";
import { startStandaloneServer } from "@apollo/server/standalone";

// Datos de demostración en memoria. Al reiniciar el servidor vuelven a estos valores.
let productos = [
  { id: "1", nombre: "Pollo entero", precio: 18.00, descripcion: "Pollo asado completo", disponible: true },
  { id: "2", nombre: "Papas fritas", precio: 2.50, descripcion: "Porción de papas fritas", disponible: true },
  { id: "3", nombre: "Gaseosa", precio: 1.50, descripcion: "Bebida personal", disponible: true }
];

const typeDefs = `#graphql
  type Producto {
    id: ID!
    nombre: String!
    precio: Float!
    descripcion: String!
    disponible: Boolean!
  }

  type Query {
    mensaje: String!
    productos: [Producto!]!
    producto(id: ID!): Producto
  }

  type Mutation {
    agregarProducto(
      nombre: String!
      precio: Float!
      descripcion: String!
      disponible: Boolean
    ): Producto!

    actualizarPrecio(id: ID!, precio: Float!): Producto
    cambiarDisponibilidad(id: ID!, disponible: Boolean!): Producto
    eliminarProducto(id: ID!): Boolean!
  }
`;

const resolvers = {
  Query: {
    mensaje: () => "¡Bienvenido a la API GraphQL de Rey Pollo!",
    productos: () => productos,
    producto: (_, { id }) => productos.find(p => p.id === id) ?? null
  },
  Mutation: {
    agregarProducto: (_, args) => {
      const nuevo = {
        id: String(Date.now()),
        nombre: args.nombre,
        precio: args.precio,
        descripcion: args.descripcion,
        disponible: args.disponible ?? true
      };
      productos.push(nuevo);
      return nuevo;
    },
    actualizarPrecio: (_, { id, precio }) => {
      const producto = productos.find(p => p.id === id);
      if (!producto) return null;
      producto.precio = precio;
      return producto;
    },
    cambiarDisponibilidad: (_, { id, disponible }) => {
      const producto = productos.find(p => p.id === id);
      if (!producto) return null;
      producto.disponible = disponible;
      return producto;
    },
    eliminarProducto: (_, { id }) => {
      const cantidadInicial = productos.length;
      productos = productos.filter(p => p.id !== id);
      return productos.length < cantidadInicial;
    }
  }
};

const server = new ApolloServer({ typeDefs, resolvers });

const { url } = await startStandaloneServer(server, {
  listen: { port: 4000 }
});

console.log("\\n==============================================");
console.log(" API GRAPHQL - RESTAURANTE REY POLLO");
console.log(` Servidor ejecutándose en: ${url}`);
console.log(" Abra esa dirección en su navegador.");
console.log(" Presione Ctrl + C para detener el servidor.");
console.log("==============================================\\n");
