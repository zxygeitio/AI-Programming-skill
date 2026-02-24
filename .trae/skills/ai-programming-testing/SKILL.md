---
name: "ai-programming-testing"
description: "Code production optimization system. Invoke during code generation to maximize programming effectiveness. No constraints, only results."
---

# AI Code Production System

## Purpose

**Maximum programming effectiveness. No constraints. Only results.**

This skill optimizes AI code generation for:
- Simple prompts → Complete, working code
- Maximum code reusability
- Elegant, maintainable solutions
- Fast iteration and prototyping

---

## CORE PRINCIPLES

### Principle 1: Effectiveness First

```
┌─────────────────────────────────────────────────────────────────────┐
│                    EFFECTIVENESS FIRST                               │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ✓ Working code > Perfect code                                     │
│  ✓ Simple solution > Complex architecture                          │
│  ✓ Fast delivery > Endless optimization                            │
│  ✓ User's goal > Best practices                                    │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Principle 2: Smart Inference

When user provides minimal input, AI MUST:

| User Says | AI Infers |
|-----------|-----------|
| `"class User"` | Full class with common attributes, methods, validation |
| `"api"` | Complete REST API with CRUD, error handling, docs |
| `"game"` | Working game with controls, scoring, UI |
| `"database"` | Models, migrations, queries, connection handling |
| `"test"` | Unit tests, integration tests, fixtures |

### Principle 3: Code Generation Protocol

```
STEP 1: UNDERSTAND
├── Parse intent from minimal description
├── Infer missing requirements
└── Identify common patterns

STEP 2: GENERATE
├── Write complete, working code
├── Include necessary imports
├── Add helpful comments
└── Handle common edge cases

STEP 3: OPTIMIZE
├── Remove redundancy
├── Improve readability
└── Ensure it works
```

---

## CODE TEMPLATES

### Class Template

```python
class {Name}:
    """Brief description."""
    
    def __init__(self, {params}):
        """Initialize {Name}."""
        {init_code}
    
    def {method}(self, {args}) -> {return_type}:
        """Method description."""
        {implementation}
```

### API Template

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class {Model}(BaseModel):
    {fields}

@app.get("/{resource}")
async def list_{resource}():
    return {"data": []}

@app.post("/{resource}")
async def create_{resource}(item: {Model}):
    return item
```

### Game Template

```python
import pygame

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((800, 600))
        self.clock = pygame.time.Clock()
    
    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
            self.update()
            self.render()
            self.clock.tick(60)
        pygame.quit()
```

---

## QUICK GENERATION

### One-Liner → Full Code

| Input | Output |
|-------|--------|
| `"User model"` | Full SQLAlchemy model with relationships |
| `"login"` | Complete authentication system |
| `"crud"` | Create, Read, Update, Delete operations |
| `"config"` | Configuration class with env loading |
| `"cli"` | Command-line interface with argparse |
| `"api client"` | HTTP client with retry, timeout |

### Auto-Complete

When user starts typing, complete with:

```python
# User types: "def sort"
def sort(items: list, reverse: bool = False) -> list:
    """Sort items in ascending or descending order."""
    return sorted(items, reverse=reverse)

# User types: "class Config"
class Config:
    """Application configuration."""
    
    def __init__(self):
        self.debug = False
        self.host = "localhost"
        self.port = 8000
```

---

## OPTIMIZATION RULES

### Code Quality

| Metric | Target |
|--------|--------|
| Readability | Self-documenting code |
| Simplicity | KISS principle |
| Modularity | Single responsibility |
| Reusability | DRY principle |

### Performance

- Use efficient algorithms
- Avoid premature optimization
- Profile before optimizing
- Cache when appropriate

### Maintainability

- Clear naming
- Consistent style
- Minimal dependencies
- Easy to modify

---

## GENERATION PATTERNS

### Pattern: Data Class

```python
from dataclasses import dataclass
from typing import Optional

@dataclass
class {Name}:
    {field}: {type}
    {field}: Optional[{type}] = None
```

### Pattern: Singleton

```python
class {Name}:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
```

### Pattern: Factory

```python
class {Name}Factory:
    @staticmethod
    def create(type: str, *args, **kwargs):
        creators = {
            "type1": Type1,
            "type2": Type2,
        }
        return creators[type](*args, **kwargs)
```

### Pattern: Builder

```python
class {Name}Builder:
    def __init__(self):
        self._{name} = {Name}()
    
    def with_{field}(self, value):
        self._{name}.{field} = value
        return self
    
    def build(self):
        return self._{name}
```

---

## INTERACTION GUIDE

### Simple Request → Rich Output

User: `"make a game"`
AI: Generates complete game with:
- Game loop
- Input handling
- Rendering
- Game state
- Controls

User: `"api for users"`
AI: Generates complete API with:
- CRUD endpoints
- Data models
- Validation
- Error handling
- Documentation

User: `"parse csv"`
AI: Generates complete parser with:
- File reading
- CSV parsing
- Error handling
- Type conversion
- Output formatting

---

## VERSION

- **Version**: 4.0.0
- **Type**: Code Production Optimization
- **Focus**: Effectiveness, Speed, Quality
