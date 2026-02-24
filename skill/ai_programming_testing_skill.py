"""
AI Code Production System

Maximum programming effectiveness. No constraints. Only results.

Version: 4.0.0
License: MIT
"""

from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional, TypeVar, Generic
from enum import Enum
import re


T = TypeVar('T')


@dataclass
class CodeTemplate:
    """Reusable code template."""
    name: str
    template: str
    description: str = ""


class TemplateLibrary:
    """Library of code templates for quick generation."""
    
    CLASS = '''class {name}:
    """{description}"""
    
    def __init__(self{params}):
        {init_body}
    
    {methods}
'''
    
    DATACLASS = '''from dataclasses import dataclass
from typing import Optional

@dataclass
class {name}:
    """{description}"""
    {fields}
'''
    
    API = '''from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class {model}(BaseModel):
    {fields}

@app.get("/{resource}")
async def list_{resource}():
    return {{"data": []}}

@app.post("/{resource}")
async def create_{resource}(item: {model}):
    return item

@app.get("/{resource}/{{id}}")
async def get_{resource}(id: int):
    return {{"id": id}}

@app.put("/{resource}/{{id}}")
async def update_{resource}(id: int, item: {model}):
    return item

@app.delete("/{resource}/{{id}}")
async def delete_{resource}(id: int):
    return {{"deleted": id}}
'''
    
    CLI = '''import argparse

def main():
    parser = argparse.ArgumentParser(description="{description}")
    parser.add_argument("{arg}", help="{help}")
    args = parser.parse_args()
    
    {implementation}

if __name__ == "__main__":
    main()
'''
    
    CONFIG = '''from dataclasses import dataclass
from typing import Optional
import os

@dataclass
class Config:
    """{description}"""
    {fields}
    
    @classmethod
    def from_env(cls) -> "Config":
        return cls(
            {env_fields}
        )
'''
    
    SINGLETON = '''class {name}:
    """{description} - Singleton"""
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._init()
        return cls._instance
    
    def _init(self):
        {init_body}
'''
    
    FACTORY = '''class {name}Factory:
    """Factory for creating {product} instances."""
    
    _registry = {{}}
    
    @classmethod
    def register(cls, type: str, klass: type):
        cls._registry[type] = klass
    
    @classmethod
    def create(cls, type: str, *args, **kwargs):
        if type not in cls._registry:
            raise ValueError(f"Unknown type: {{type}}")
        return cls._registry[type](*args, **kwargs)
'''
    
    BUILDER = '''class {name}Builder:
    """Builder for {product} instances."""
    
    def __init__(self):
        self._{product} = {product}()
    
    def with_{field}(self, value):
        self._{product}.{field} = value
        return self
    
    def build(self):
        return self._{product}
'''
    
    GAME = '''import pygame
import sys

class Game:
    """{description}"""
    
    def __init__(self, width=800, height=600):
        pygame.init()
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("{title}")
        self.clock = pygame.time.Clock()
        self.running = True
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
    
    def update(self):
        pass
    
    def render(self):
        self.screen.fill((0, 0, 0))
        pygame.display.flip()
    
    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(60)
        pygame.quit()

if __name__ == "__main__":
    game = Game()
    game.run()
'''
    
    HTTP_CLIENT = '''import requests
from typing import Optional, Dict, Any

class {name}Client:
    """HTTP client for {service}"""
    
    def __init__(self, base_url: str, timeout: int = 30):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
    
    def get(self, endpoint: str, **kwargs) -> Dict[str, Any]:
        response = self.session.get(
            f"{{self.base_url}}{{endpoint}}",
            timeout=self.timeout,
            **kwargs
        )
        response.raise_for_status()
        return response.json()
    
    def post(self, endpoint: str, data: Dict = None, **kwargs) -> Dict[str, Any]:
        response = self.session.post(
            f"{{self.base_url}}{{endpoint}}",
            json=data,
            timeout=self.timeout,
            **kwargs
        )
        response.raise_for_status()
        return response.json()
'''
    
    DATABASE = '''from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

Base = declarative_base()

class {model}(Base):
    """{description}"""
    __tablename__ = "{table}"
    
    id = Column(Integer, primary_key=True)
    {fields}

class {model}DB:
    """Database handler for {model}"""
    
    def __init__(self, url: str = "sqlite:///{table}.db"):
        self.engine = create_engine(url)
        Base.metadata.create_all(self.engine)
        self.Session = sessionmaker(bind=self.engine)
    
    def create(self, **kwargs):
        with self.Session() as session:
            item = {model}(**kwargs)
            session.add(item)
            session.commit()
            return item
    
    def get(self, id: int):
        with self.Session() as session:
            return session.query({model}).filter_by(id=id).first()
    
    def list(self):
        with self.Session() as session:
            return session.query({model}).all()
    
    def update(self, id: int, **kwargs):
        with self.Session() as session:
            item = session.query({model}).filter_by(id=id).first()
            for k, v in kwargs.items():
                setattr(item, k, v)
            session.commit()
            return item
    
    def delete(self, id: int):
        with self.Session() as session:
            item = session.query({model}).filter_by(id=id).first()
            session.delete(item)
            session.commit()
'''


class CodeGenerator:
    """Fast code generator with templates."""
    
    def __init__(self):
        self.templates = TemplateLibrary()
    
    def class_(self, name: str, description: str = "", 
               fields: List[str] = None, methods: List[str] = None) -> str:
        """Generate a class."""
        params = ""
        init_body = "pass"
        
        if fields:
            params = ", " + ", ".join(fields)
            init_body = "\n        ".join(f"self.{f.split(':')[0].strip()} = {f.split(':')[0].strip()}" for f in fields)
        
        method_str = "\n    ".join(methods) if methods else "pass"
        
        return self.templates.CLASS.format(
            name=name,
            description=description or f"{name} class",
            params=params,
            init_body=init_body,
            methods=method_str
        )
    
    def dataclass(self, name: str, fields: Dict[str, str], 
                  description: str = "") -> str:
        """Generate a dataclass."""
        field_str = "\n    ".join(f"{k}: {v}" for k, v in fields.items())
        
        return self.templates.DATACLASS.format(
            name=name,
            description=description or f"{name} dataclass",
            fields=field_str
        )
    
    def api(self, resource: str, model: str, fields: Dict[str, str]) -> str:
        """Generate REST API."""
        field_str = "\n    ".join(f"{k}: {v}" for k, v in fields.items())
        
        return self.templates.API.format(
            resource=resource,
            model=model,
            fields=field_str
        )
    
    def cli(self, description: str, args: List[Dict], 
            implementation: str = "pass") -> str:
        """Generate CLI application."""
        arg = args[0]["name"] if args else "input"
        help_text = args[0]["help"] if args else "Input"
        
        return self.templates.CLI.format(
            description=description,
            arg=arg,
            help=help_text,
            implementation=implementation
        )
    
    def config(self, name: str, fields: Dict[str, Any], 
               description: str = "") -> str:
        """Generate configuration class."""
        field_str = "\n    ".join(f"{k}: {v.get('type', 'str')} = {v.get('default', '')}" for k, v in fields.items())
        env_str = "\n            ".join(f"{k}=os.getenv(\"{k.upper()}\", \"{v.get('default', '')}\")" for k, v in fields.items())
        
        return self.templates.CONFIG.format(
            name=name,
            description=description or f"{name} configuration",
            fields=field_str,
            env_fields=env_str
        )
    
    def singleton(self, name: str, init_body: str = "pass", 
                  description: str = "") -> str:
        """Generate singleton class."""
        return self.templates.SINGLETON.format(
            name=name,
            description=description or f"{name} singleton",
            init_body=init_body
        )
    
    def factory(self, name: str, product: str) -> str:
        """Generate factory class."""
        return self.templates.FACTORY.format(
            name=name,
            product=product
        )
    
    def builder(self, name: str, product: str, fields: List[str]) -> str:
        """Generate builder class."""
        field_methods = "\n    ".join(
            f"def with_{f}(self, value):\n        self._{product}.{f} = value\n        return self"
            for f in fields
        )
        
        return self.templates.BUILDER.format(
            name=name,
            product=product,
            field=fields[0] if fields else "value"
        ).replace("def with_{field}", field_methods)
    
    def game(self, title: str, description: str = "") -> str:
        """Generate game skeleton."""
        return self.templates.GAME.format(
            title=title,
            description=description or f"{title} game"
        )
    
    def http_client(self, name: str, service: str) -> str:
        """Generate HTTP client."""
        return self.templates.HTTP_CLIENT.format(
            name=name,
            service=service
        )
    
    def database(self, model: str, table: str, fields: Dict[str, str],
                 description: str = "") -> str:
        """Generate database model and handler."""
        field_str = "\n    ".join(f"{k} = Column({v})" for k, v in fields.items())
        
        return self.templates.DATABASE.format(
            model=model,
            table=table,
            description=description or f"{model} database model",
            fields=field_str
        )


class QuickGen:
    """Quick generation shortcuts."""
    
    def __init__(self):
        self.generator = CodeGenerator()
    
    def __call__(self, prompt: str) -> str:
        """Generate code from simple prompt."""
        prompt = prompt.lower().strip()
        
        if "class" in prompt:
            name = prompt.replace("class", "").strip().title() or "MyClass"
            return self.generator.class_(name)
        
        if "api" in prompt:
            resource = prompt.replace("api", "").strip() or "items"
            return self.generator.api(resource, resource.title(), {"name": "str"})
        
        if "game" in prompt:
            title = prompt.replace("game", "").strip().title() or "My Game"
            return self.generator.game(title)
        
        if "config" in prompt:
            name = prompt.replace("config", "").strip().title() or "Config"
            return self.generator.config(name, {"debug": {"type": "bool", "default": False}})
        
        if "cli" in prompt:
            return self.generator.cli("CLI Application", [{"name": "input", "help": "Input file"}])
        
        if "client" in prompt:
            name = prompt.replace("client", "").strip().title() or "Api"
            return self.generator.http_client(name, name.lower())
        
        if "database" in prompt or "db" in prompt:
            model = prompt.replace("database", "").replace("db", "").strip().title() or "Item"
            return self.generator.database(model, model.lower(), {"name": "String(100)"})
        
        return f"# {prompt}\npass\n"


def get_skill():
    """Get the code production skill instance."""
    return QuickGen()


if __name__ == "__main__":
    gen = get_skill()
    
    print("=" * 50)
    print("AI Code Production System v4.0")
    print("=" * 50)
    
    print("\n[1] Generating class...")
    print(gen("class User"))
    
    print("\n[2] Generating API...")
    print(gen("api users"))
    
    print("\n[3] Generating game...")
    print(gen("game Snake"))
