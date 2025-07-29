import json
import random
from datetime import datetime, timedelta
from app import db
from models import ClothingItem, Outfit, WeeklyPlan
from color_psychology import ColorPsychology

class CharismaEngine:
    """Advanced charisma and confidence-building outfit generation engine"""
    
    def __init__(self):
        self.color_psychology = ColorPsychology()
        self.load_tips_data()
    
    def load_tips_data(self):
        """Load grooming and body language tips"""
        try:
            with open('data/grooming_tips.json', 'r') as f:
                self.grooming_tips = json.load(f)
        except FileNotFoundError:
            self.grooming_tips = {}
        
        try:
            with open('data/body_language_tips.json', 'r') as f:
                self.body_language_tips = json.load(f)
        except FileNotFoundError:
            self.body_language_tips = {}
    
    def calculate_color_psychology_score(self, color, item_type):
        """Calculate color psychology score for confidence building"""
        return self.color_psychology.get_confidence_score(color, item_type)
    
    def calculate_confidence_boost(self, color, item_type, formality, fit_rating, brand):
        """Calculate overall confidence boost score"""
        score = 0
        
        # Color psychology contribution (30%)
        color_score = self.color_psychology.get_confidence_score(color, item_type)
        score += color_score * 0.3
        
        # Fit rating contribution (40%)
        score += fit_rating * 0.4
        
        # Formality bonus (20%)
        formality_bonus = {'casual': 0.5, 'business': 0.7, 'formal': 1.0}
        score += formality_bonus.get(formality, 0.5) * 2.0
        
        # Brand prestige bonus (10%)
        premium_brands = ['hugo boss', 'armani', 'brooks brothers', 'ralph lauren', 'zara']
        if brand.lower() in premium_brands:
            score += 1.0
        
        return min(10, max(1, round(score)))
    
    def calculate_charisma_score(self, shirt, pants, shoes=None, accessories=None):
        """Calculate comprehensive charisma score for an outfit combination"""
        score = 0
        factors = []
        
        # Color harmony and psychology (25%)
        color_harmony = self.color_psychology.calculate_color_harmony(
            shirt.color, pants.color, shoes.color if shoes else None
        )
        score += color_harmony * 2.5
        factors.append(f"Color Harmony: {color_harmony}/10")
        
        # Fit quality (25%)
        avg_fit = (shirt.fit_rating + pants.fit_rating + (shoes.fit_rating if shoes else 8)) / (3 if shoes else 2)
        score += avg_fit * 0.25
        factors.append(f"Fit Quality: {avg_fit:.1f}/10")
        
        # Formality matching (20%)
        formality_match = self.calculate_formality_match(shirt, pants, shoes)
        score += formality_match * 2.0
        factors.append(f"Style Cohesion: {formality_match}/10")
        
        # Confidence boost average (15%)
        avg_confidence = (shirt.confidence_boost + pants.confidence_boost + 
                         (shoes.confidence_boost if shoes else 7)) / (3 if shoes else 2)
        score += avg_confidence * 0.15
        factors.append(f"Confidence Factor: {avg_confidence:.1f}/10")
        
        # Accessory enhancement (10%)
        accessory_bonus = self.calculate_accessory_bonus(accessories, shirt, pants)
        score += accessory_bonus
        factors.append(f"Accessory Boost: {accessory_bonus}/10")
        
        # Boldness factor (5%) - avoid boring combinations
        boldness = self.calculate_boldness_factor(shirt, pants, shoes)
        score += boldness * 0.5
        factors.append(f"Boldness: {boldness}/10")
        
        return min(10, max(1, score)), factors
    
    def calculate_formality_match(self, shirt, pants, shoes=None):
        """Calculate how well formality levels match"""
        formality_scores = {'casual': 1, 'business': 2, 'formal': 3}
        
        shirt_score = formality_scores.get(shirt.formality, 1)
        pants_score = formality_scores.get(pants.formality, 1)
        shoes_score = formality_scores.get(shoes.formality, 2) if shoes else 2
        
        # Calculate variance - lower variance = better match
        avg_score = (shirt_score + pants_score + shoes_score) / 3
        variance = sum((score - avg_score) ** 2 for score in [shirt_score, pants_score, shoes_score]) / 3
        
        # Convert to 1-10 scale (lower variance = higher score)
        match_score = max(1, 10 - (variance * 3))
        return round(match_score)
    
    def calculate_accessory_bonus(self, accessories, shirt, pants):
        """Calculate bonus from accessories"""
        if not accessories:
            return 5  # neutral score
        
        bonus = 5
        accessory_items = ClothingItem.query.filter(ClothingItem.id.in_(accessories)).all()
        
        for accessory in accessory_items:
            # Quality accessories boost confidence
            bonus += accessory.confidence_boost * 0.2
            
            # Color coordination bonus
            if (accessory.color == shirt.color or accessory.color == pants.color or 
                accessory.color in ['black', 'brown', 'silver', 'gold']):  # neutral colors
                bonus += 0.5
        
        return min(10, max(1, round(bonus)))
    
    def calculate_boldness_factor(self, shirt, pants, shoes=None):
        """Calculate boldness to avoid boring combinations"""
        boldness = 5  # baseline
        
        # Avoid all-gray, all-beige combinations
        dull_colors = ['gray', 'grey', 'beige', 'tan']
        if shirt.color in dull_colors and pants.color in dull_colors:
            boldness -= 3
        
        # Reward bold color choices
        bold_colors = ['red', 'royal blue', 'emerald', 'purple', 'maroon']
        if shirt.color in bold_colors or pants.color in bold_colors:
            boldness += 2
        
        # Reward pattern mixing (if we had pattern data)
        # This could be extended with pattern recognition
        
        return max(1, min(10, boldness))
    
    def generate_charismatic_outfit(self, shirts, pants, shoes_list, accessories, occasion, weather):
        """Generate the most charismatic outfit combination"""
        best_combo = None
        best_score = 0
        
        # Filter items based on weather and occasion
        suitable_shirts = self.filter_by_weather_and_occasion(shirts, weather, occasion)
        suitable_pants = self.filter_by_weather_and_occasion(pants, weather, occasion)
        suitable_shoes = self.filter_by_weather_and_occasion(shoes_list, weather, occasion)
        
        if not suitable_shirts or not suitable_pants:
            return None
        
        # Try different combinations
        for shirt in suitable_shirts[:10]:  # Limit to avoid too many combinations
            for pant in suitable_pants[:10]:
                for shoe in suitable_shoes[:5] if suitable_shoes else [None]:
                    # Select complementary accessories
                    selected_accessories = self.select_accessories(accessories, shirt, pant, occasion)
                    
                    # Calculate charisma score
                    score, factors = self.calculate_charisma_score(shirt, pant, shoe, selected_accessories)
                    
                    if score > best_score:
                        best_score = score
                        best_combo = {
                            'shirt': shirt,
                            'pants': pant,
                            'shoes': shoe,
                            'accessories': selected_accessories,
                            'accessory_ids': selected_accessories or [],
                            'charisma_score': score,
                            'confidence_level': self.get_confidence_level(score),
                            'factors': factors
                        }
        
        return best_combo
    
    def filter_by_weather_and_occasion(self, items, weather, occasion):
        """Filter clothing items based on weather and occasion"""
        filtered = []
        
        # Weather filtering
        weather_seasons = {
            'hot': ['summer', 'all'],
            'warm': ['spring', 'summer', 'all'],
            'mild': ['spring', 'fall', 'all'],
            'cool': ['fall', 'winter', 'all'],
            'cold': ['winter', 'all']
        }
        
        suitable_seasons = weather_seasons.get(weather, ['all'])
        
        # Occasion filtering
        occasion_formalities = {
            'work': ['business', 'formal'],
            'business': ['business', 'formal'],
            'formal': ['formal'],
            'date': ['business', 'formal'],
            'casual': ['casual', 'business'],
            'weekend': ['casual'],
            'general': ['casual', 'business']
        }
        
        suitable_formalities = occasion_formalities.get(occasion, ['casual', 'business'])
        
        for item in items:
            if (item.season in suitable_seasons and 
                item.formality in suitable_formalities):
                filtered.append(item)
        
        # Sort by confidence boost
        return sorted(filtered, key=lambda x: x.confidence_boost, reverse=True)
    
    def select_accessories(self, accessories, shirt, pants, occasion):
        """Select complementary accessories for the outfit"""
        if not accessories:
            return []
        
        selected = []
        
        # Business/formal occasions benefit from watches and ties
        if occasion in ['work', 'business', 'formal', 'date']:
            watch = next((a for a in accessories if a.accessory_type == 'watch'), None)
            if watch:
                selected.append(watch.id)
            
            if shirt.type == 'dress shirt':
                tie = next((a for a in accessories if a.accessory_type == 'tie'), None)
                if tie:
                    selected.append(tie.id)
        
        # Add belt if available
        belt = next((a for a in accessories if a.accessory_type == 'belt'), None)
        if belt:
            selected.append(belt.id)
        
        # Add one more accessory for style
        remaining = [a for a in accessories if a.id not in selected]
        if remaining:
            best_accessory = max(remaining, key=lambda x: x.confidence_boost)
            selected.append(best_accessory.id)
        
        return selected[:3]  # Limit to 3 accessories to avoid overdressing
    
    def get_confidence_level(self, charisma_score):
        """Convert charisma score to confidence level"""
        if charisma_score >= 9:
            return 'Elite'
        elif charisma_score >= 7:
            return 'High'
        elif charisma_score >= 5:
            return 'Medium'
        else:
            return 'Low'
    
    def generate_weekly_plan(self, monday_date):
        """Generate a full week of charismatic outfits"""
        occasions = ['work', 'work', 'work', 'work', 'work', 'weekend', 'casual']
        day_names = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday']
        
        # Get all items
        shirts = ClothingItem.query.filter_by(type='shirt').all()
        pants = ClothingItem.query.filter_by(type='pants').all()
        shoes = ClothingItem.query.filter_by(type='shoes').all()
        accessories = ClothingItem.query.filter_by(type='accessory').all()
        
        if len(shirts) < 3 or len(pants) < 3:
            return None
        
        outfit_ids = {}
        used_combinations = set()
        
        for i, occasion in enumerate(occasions):
            # Generate outfit for this day
            attempts = 0
            while attempts < 20:  # Avoid infinite loop
                combo = self.generate_charismatic_outfit(shirts, pants, shoes, accessories, occasion, 'mild')
                if combo:
                    # Create unique identifier for this combination
                    combo_id = f"{combo['shirt'].id}-{combo['pants'].id}"
                    
                    if combo_id not in used_combinations:
                        # Create outfit record
                        outfit = Outfit(
                            name=f"{day_names[i].title()} Outfit",
                            occasion=occasion,
                            charisma_score=combo['charisma_score'],
                            confidence_level=combo['confidence_level'],
                            shirt_id=combo['shirt'].id,
                            pants_id=combo['pants'].id,
                            shoes_id=combo['shoes'].id if combo['shoes'] else None,
                            accessories=combo['accessory_ids']
                        )
                        
                        db.session.add(outfit)
                        db.session.flush()  # Get the ID
                        
                        outfit_ids[f"{day_names[i]}_outfit_id"] = outfit.id
                        used_combinations.add(combo_id)
                        break
                
                attempts += 1
            
            if attempts >= 20:
                # Fallback: create a basic outfit
                shirt = random.choice(shirts)
                pant = random.choice(pants)
                outfit = Outfit(
                    name=f"{day_names[i].title()} Outfit",
                    occasion=occasion,
                    charisma_score=5.0,
                    confidence_level='Medium',
                    shirt_id=shirt.id,
                    pants_id=pant.id
                )
                db.session.add(outfit)
                db.session.flush()
                outfit_ids[f"{day_names[i]}_outfit_id"] = outfit.id
        
        # Create weekly plan
        weekly_plan = WeeklyPlan(
            week_start=monday_date,
            **outfit_ids
        )
        
        return weekly_plan
    
    def get_grooming_tips(self, outfit):
        """Get contextual grooming tips based on outfit"""
        confidence_level = outfit.confidence_level.lower()
        occasion = outfit.occasion
        
        tips = []
        
        # Base tips from data
        if confidence_level in self.grooming_tips:
            tips.extend(self.grooming_tips[confidence_level][:3])
        
        # Occasion-specific tips
        if occasion == 'formal':
            tips.append("Ensure nails are clean and trimmed")
            tips.append("Use a subtle, high-quality cologne")
        elif occasion == 'business':
            tips.append("Keep facial hair well-groomed")
            tips.append("Ensure shoes are polished")
        
        return tips[:4]  # Limit to 4 tips
    
    def get_body_language_tips(self, confidence_level):
        """Get body language tips based on confidence level"""
        level = confidence_level.lower()
        
        if level in self.body_language_tips:
            return self.body_language_tips[level][:3]
        
        return [
            "Stand tall with shoulders back",
            "Make confident eye contact",
            "Use purposeful gestures"
        ]
    
    def get_charisma_breakdown(self, outfit):
        """Get detailed charisma score breakdown"""
        if not all([outfit.shirt, outfit.pants]):
            return {}
        
        score, factors = self.calculate_charisma_score(
            outfit.shirt, outfit.pants, outfit.shoes
        )
        
        return {
            'total_score': score,
            'factors': factors,
            'confidence_level': self.get_confidence_level(score)
        }
    
    def update_charisma_score(self, outfit, rating):
        """Update outfit charisma score based on user feedback"""
        # Weighted average of original score and user experience
        user_experience = (rating.user_rating + rating.confidence_felt) / 2
        
        # Give more weight to user experience over time
        weight = 0.3  # 30% user feedback, 70% original algorithm
        
        new_score = (outfit.charisma_score * (1 - weight)) + (user_experience * weight)
        outfit.charisma_score = round(new_score, 2)
        outfit.confidence_level = self.get_confidence_level(new_score)
