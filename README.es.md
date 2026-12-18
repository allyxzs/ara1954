# ara1954 · Restaurant Menu Engineering Lab

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Popularidad × margen: encuentra tus estrellas antes de reimprimir el menú.**

## Qué hace

Clasifica cada plato en los cuadrantes de la ingeniería de menú — estrellas, caballos de carga, enigmas y perros — usando el margen mediano y las ventas medianas del propio menú, con contribución, % de costo, participación en popularidad y un movimiento sugerido por plato, además del gráfico de cuadrantes generado por la herramienta.

## Demo (determinista, sin conexión)

```bash
./bin/ara1954 demo
./bin/ara1954 analyze exemplo/menu.json
```

```json
{
  "dishes": [
    {
      "name": "Feijoada completa",
      "price": 64,
      "cost": 22,
      "margin": 42,
      "food_cost_pct": 34.38,
      "sold": 340,
      "revenue": 21760,
      "contribution": 14280,
      "class": "star",
      "action": "protect_and_promote",
      "popularity_pct": 20.92
    },
    {
      "name": "Moqueca de peixe",
      "price": 89,
      "cost": 34,
      "margin": 55,
      "food_cost_pct": 38.2,
      "sold": 210,
      "revenue": 18690,
      "contribution": 11550,
      "class": "star",
      "action": "protect_and_promote",
      "popularity_pct": 12.92
    },
    {
      "name": "Escondidinho de carne seca",
      "price": 58,
      "cost": 24,
      "margin": 34,
      "food_cost_pct": 41.38,
      "sold": 260,
      "revenue": 15080,
      "contribution": 8840,
      "class": "plowhorse",
      "action": "raise_margin_gently",
      "popularity_pct": 16.0
    },
    {
      "name": "Frango grelhado",
      "price": 48,
      "cost": 21,
      "margin": 27,
      "food_cost_pct": 43.75,
      "sold": 300,
      "revenue": 14400,
      "contribution": 8100,
      "class": "plowhorse",
      "action": "raise_margin_gently",
      "popularity_pct": 18.46
    },
    {
      "name": "Petit gâteau",
      "price": 36,
      "cost": 11,
      "margin": 25,
      "food_cost_pct": 30.56,
      "sold": 190,
      "revenue": 6840,
      "contribution": 4750,
      "class": "dog",
      "action": "rework_or_remove",
      "popularity_pct": 11.69
    },
    {
      "name": "Risoto de cogumelos",
      "price": 72,
      "cost": 26,
      "margin": 46,
      "food_cost_pct": 36.11,
      "sold": 95,
      "revenue": 6840,
      "contribution": 4370,
      "class": "puzzle",
      "action": "promote_or_reposition",
      "popularity_pct": 5.85
    },
    {
      "name": "Salada caesar",
      "price": 42,
      "cost": 15,
      "margin": 27,
      "food_cost_pct": 35.71,
      "sold": 150,
      "revenue": 6300,
      "contribution": 4050,
      "class": "dog",
      "action": "rework_or_remove",
      "popularity_pct": 9.23
    },
    {
      "name": "Salmão com maracujá",
      "price": 98,
      "cost": 52,
      "margin": 46,
      "food_cost_pct": 53.06,
      "sold": 80,
      "revenue": 7840,
      "contribution": 3680,
      "class": "puzzle",
      "action": "promote_or_reposition",
      "popularity_pct": 4.92
    }
  ],
  "median_margin": 38.0,
  "median_sold": 200.0,
  "counts": {
    "star": 2,
    "plowhorse": 2,
    "puzzle": 2,
    "dog": 2
  },
  "total_revenue": 97750,
  "total_contribution": 59620,
  "avg_food_cost_pct": 39.01,
  "warnings": [
    "many_dogs"
  ]
}
```

![Captura de la interfaz](assets/print.png)

Gráfico generado por la propia herramienta (`./bin/ara1954 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```bash
./bin/ara1954 serve        # http://127.0.0.1:19540
./bin/ara1954 --version
make check
```

Luego abre la dirección impresa (solo 127.0.0.1). La interfaz es trilingüe: inglés por defecto, con selector PT/ES y preferencia guardada.

## API local

| Endpoint | Descripción |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1954","porta":19540}` |
| `GET /api/demo` | resultado determinista de la demo |
| `POST /api/analyze` | cálculo principal, cuerpo JSON como `exemplo/menu.json` |

Todos los endpoints son JSON local; nada sale de tu máquina.

## Pruebas

```bash
make check
```

Las pruebas cubren los cálculos centrales, la validación, el determinismo del gráfico, la página trilingüe (mismas claves i18n en EN/PT/ES) y los tres README.

## Privacidad

Local-first: escucha solo en 127.0.0.1, cero dependencias, sin CDN, sin telemetría, sin red externa.

## Límites honestos

Costos, precios y ventas son estimaciones que escribes: mano de obra, alquiler, comisiones, impuestos, pérdidas y estacionalidad no se modelan, y las medianas cambian con el período elegido. Un 'perro' puede importar para la identidad o la cobertura de dietas: el laboratorio sugiere, el dueño decide.

## Licencia

MIT © 2026 allyxzs. Parte de la familia ARA (19xx — Comida, Sabor y Orígenes).
