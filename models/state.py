#!/usr/bin/python3
"""
State Module for HBNB project
The State class represents a state
and has a relationship with cities.
"""
from models.base_model import BaseModel, Base, ForeignKey
from models.base_model import Column, String, Integer, DateTime
from sqlalchemy.orm import relationship
import os
from models.city import City


class State(BaseModel, Base):
    """
     State class
     The State class represents a state and has a
     relationship with cities, either through a database or
     through a property method.
    """

    __tablename__ = "states"
    name = Column(String(128), nullable=False)
    if os.getenv("HBNB_TYPE_STORAGE") == 'db':
        cities = relationship('City', backref='state', cascade="all, delete")
        pass
    else:
        @property
        def cities(self):
            """
            The function "cities" returns a list of cities associated
            with a specific state.
            """
            from models import storage
            # Optimization: Use list comprehension instead of loop + append
            # for faster C-level iteration and reduced memory overhead
            return [city for city in storage.all(City).values()
                    if city.state_id == self.id]
