# Proyecto GraphQL - Restaurante Rey Pollo

Proyecto educativo para explicar y demostrar cómo funciona GraphQL desde Visual Studio Code.

## Requisitos
- Node.js instalado (se recomienda Node.js 20 o superior).
- Visual Studio Code.
- Conexión a internet la primera vez para instalar las dependencias.

## Cómo ejecutar
1. Descomprima la carpeta `proyecto_graphql_rey_pollo`.
2. Abra esa carpeta en Visual Studio Code.
3. Abra la terminal: **Terminal > New Terminal**.
4. Compruebe Node.js:
   ```bash
   node -v
   npm -v
   ```
5. Instale las dependencias:
   ```bash
   npm install
   ```
6. Inicie el servidor:
   ```bash
   npm start
   ```
7. Abra en el navegador la dirección:
   `http://localhost:4000/`

## Consultas para la presentación

### 1. Consultar todos los productos
```graphql
query {
  productos {
    id
    nombre
    precio
    descripcion
    disponible
  }
}
```

### 2. Consultar un producto por su ID
```graphql
query {
  producto(id: "1") {
    nombre
    precio
  }
}
```

### 3. Registrar un producto
```graphql
mutation {
  agregarProducto(
    nombre: "Combo familiar"
    precio: 22.5
    descripcion: "Pollo, papas y bebida"
    disponible: true
  ) {
    id
    nombre
    precio
  }
}
```

### 4. Actualizar el precio
Use el ID que devuelve la operación anterior:
```graphql
mutation {
  actualizarPrecio(id: "PEGAR_ID_AQUI", precio: 24.0) {
    id
    nombre
    precio
  }
}
```

### 5. Cambiar disponibilidad
```graphql
mutation {
  cambiarDisponibilidad(id: "1", disponible: false) {
    nombre
    disponible
  }
}
```

### 6. Eliminar un producto
```graphql
mutation {
  eliminarProducto(id: "2")
}
```

## ¿Qué demuestra?
- **Query:** consulta información.
- **Mutation:** registra, modifica o elimina información.
- **Type:** define la estructura de los datos.
- **Resolver:** contiene la lógica que responde a cada consulta.

## Importante
Esta demostración guarda los cambios solamente en memoria. Si se detiene o reinicia el servidor, los productos vuelven a los datos iniciales. No es todavía un sistema conectado a MySQL ni un sistema listo para producción.
