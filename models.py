from app import db
from datetime import datetime
from sqlalchemy import JSON

class ClothingItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    type = db.Column(db.String(50), nullable=False)  # shirt, pants, shoes, accessory
    color = db.Column(db.String(50), nullable=False)
    season = db.Column(db.String(20), nullable=False)  # spring, summer, fall, winter, all
    formality = db.Column(db.String(20), nullable=False)  # casual, business, formal
    image_path = db.Column(db.String(200))
    brand = db.Column(db.String(100))
    fit_rating = db.Column(db.Integer, default=5)  # 1-10 scale
    color_psychology_score = db.Column(db.Integer, default=5)  # 1-10 scale
    confidence_boost = db.Column(db.Integer, default=5)  # 1-10 scale
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Additional attributes for accessories
    accessory_type = db.Column(db.String(50))  # watch, bracelet, tie, belt, etc.
    
    def __repr__(self):
        return f'<ClothingItem {self.name}>'

class Outfit(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    occasion = db.Column(db.String(100))
    weather_condition = db.Column(db.String(50))
    charisma_score = db.Column(db.Float, default=0.0)
    confidence_level = db.Column(db.String(20), default='Medium')  # Low, Medium, High, Elite
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships to clothing items
    shirt_id = db.Column(db.Integer, db.ForeignKey('clothing_item.id'))
    pants_id = db.Column(db.Integer, db.ForeignKey('clothing_item.id'))
    shoes_id = db.Column(db.Integer, db.ForeignKey('clothing_item.id'))
    accessories = db.Column(JSON)  # Store accessory IDs as JSON array
    
    # Relationships
    shirt = db.relationship('ClothingItem', foreign_keys=[shirt_id])
    pants = db.relationship('ClothingItem', foreign_keys=[pants_id])
    shoes = db.relationship('ClothingItem', foreign_keys=[shoes_id])
    
    def __repr__(self):
        return f'<Outfit {self.name}>'

class OutfitRating(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    outfit_id = db.Column(db.Integer, db.ForeignKey('outfit.id'), nullable=False)
    user_rating = db.Column(db.Integer, nullable=False)  # 1-10 scale
    confidence_felt = db.Column(db.Integer, nullable=False)  # 1-10 scale
    compliments_received = db.Column(db.Integer, default=0)
    notes = db.Column(db.Text)
    date_worn = db.Column(db.DateTime, default=datetime.utcnow)
    
    outfit = db.relationship('Outfit', backref='ratings')
    
    def __repr__(self):
        return f'<OutfitRating {self.outfit_id}: {self.user_rating}>'

class WeeklyPlan(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    week_start = db.Column(db.Date, nullable=False)
    monday_outfit_id = db.Column(db.Integer, db.ForeignKey('outfit.id'))
    tuesday_outfit_id = db.Column(db.Integer, db.ForeignKey('outfit.id'))
    wednesday_outfit_id = db.Column(db.Integer, db.ForeignKey('outfit.id'))
    thursday_outfit_id = db.Column(db.Integer, db.ForeignKey('outfit.id'))
    friday_outfit_id = db.Column(db.Integer, db.ForeignKey('outfit.id'))
    saturday_outfit_id = db.Column(db.Integer, db.ForeignKey('outfit.id'))
    sunday_outfit_id = db.Column(db.Integer, db.ForeignKey('outfit.id'))
    
    # Relationships
    monday_outfit = db.relationship('Outfit', foreign_keys=[monday_outfit_id])
    tuesday_outfit = db.relationship('Outfit', foreign_keys=[tuesday_outfit_id])
    wednesday_outfit = db.relationship('Outfit', foreign_keys=[wednesday_outfit_id])
    thursday_outfit = db.relationship('Outfit', foreign_keys=[thursday_outfit_id])
    friday_outfit = db.relationship('Outfit', foreign_keys=[friday_outfit_id])
    saturday_outfit = db.relationship('Outfit', foreign_keys=[saturday_outfit_id])
    sunday_outfit = db.relationship('Outfit', foreign_keys=[sunday_outfit_id])
    
    def __repr__(self):
        return f'<WeeklyPlan {self.week_start}>'
