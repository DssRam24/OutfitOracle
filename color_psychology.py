class ColorPsychology:
    """Color psychology engine for confidence and charisma building"""
    
    def __init__(self):
        # Color confidence mappings based on psychology research
        self.color_confidence = {
            # High confidence colors
            'black': 9,      # Authority, sophistication, power
            'navy': 8,       # Trust, professionalism, stability
            'red': 8,        # Confidence, passion, attention
            'white': 7,      # Clean, fresh, honest
            'charcoal': 8,   # Sophisticated, modern
            'burgundy': 7,   # Refined, luxurious
            'royal blue': 8, # Confidence, trust
            'emerald': 7,    # Wealth, sophistication
            
            # Medium confidence colors
            'grey': 6,       # Neutral, balanced
            'blue': 7,       # Trustworthy, calm
            'green': 6,      # Natural, calming
            'brown': 6,      # Reliable, grounded
            'purple': 6,     # Creative, unique
            'maroon': 7,     # Rich, mature
            'forest green': 6, # Stable, natural
            
            # Lower confidence colors (avoid for charisma building)
            'beige': 4,      # Safe but boring
            'tan': 4,        # Neutral but uninspiring
            'light grey': 4, # Can appear washed out
            'yellow': 3,     # Can appear weak in formal settings
            'pink': 3,       # Context-dependent
            'orange': 4,     # Bold but can be overwhelming
        }
        
        # Color combinations that work well together
        self.powerful_combinations = [
            ('black', 'white'),
            ('navy', 'white'),
            ('charcoal', 'white'),
            ('black', 'grey'),
            ('navy', 'grey'),
            ('burgundy', 'white'),
            ('royal blue', 'white'),
            ('black', 'red'),  # accent pieces only
        ]
        
        # Colors to avoid combining
        self.avoid_combinations = [
            ('beige', 'tan'),
            ('light grey', 'beige'),
            ('yellow', 'green'),
            ('orange', 'red'),
            ('pink', 'red'),
        ]
    
    def get_confidence_score(self, color, item_type):
        """Get confidence score for a specific color and item type"""
        base_score = self.color_confidence.get(color.lower(), 5)
        
        # Adjust based on item type
        if item_type == 'shirt':
            # Shirts have more impact on perception
            return min(10, base_score + 1)
        elif item_type == 'pants':
            # Pants are foundation pieces
            return base_score
        elif item_type == 'shoes':
            # Quality shoes can elevate an outfit
            if color.lower() in ['black', 'brown', 'navy']:
                return min(10, base_score + 1)
        elif item_type == 'accessory':
            # Accessories add personality
            return min(10, base_score)
        
        return base_score
    
    def calculate_color_harmony(self, shirt_color, pants_color, shoes_color=None):
        """Calculate how well colors work together for maximum charisma"""
        score = 5  # baseline
        
        shirt_color = shirt_color.lower()
        pants_color = pants_color.lower()
        shoes_color = shoes_color.lower() if shoes_color else 'black'
        
        # Check for powerful combinations
        if (shirt_color, pants_color) in self.powerful_combinations or \
           (pants_color, shirt_color) in self.powerful_combinations:
            score += 3
        
        # Check for combinations to avoid
        if (shirt_color, pants_color) in self.avoid_combinations or \
           (pants_color, shirt_color) in self.avoid_combinations:
            score -= 3
        
        # Neutral colors are always safe
        neutral_colors = ['black', 'white', 'grey', 'navy', 'brown', 'charcoal']
        if shirt_color in neutral_colors and pants_color in neutral_colors:
            score += 2
        
        # Classic business combinations
        classic_combos = [
            ('white', 'black'),
            ('white', 'navy'),
            ('white', 'charcoal'),
            ('light blue', 'navy'),
            ('light blue', 'charcoal'),
        ]
        
        if (shirt_color, pants_color) in classic_combos or \
           (pants_color, shirt_color) in classic_combos:
            score += 2
        
        # Monochromatic schemes (different shades of same color)
        if self.is_monochromatic(shirt_color, pants_color):
            score += 1
        
        # Shoes coordination
        if shoes_color:
            if shoes_color in ['black', 'brown'] and pants_color in neutral_colors:
                score += 1
            elif shoes_color == pants_color:
                score += 1
        
        # Contrast bonus for visual interest
        if self.has_good_contrast(shirt_color, pants_color):
            score += 1
        
        return max(1, min(10, score))
    
    def is_monochromatic(self, color1, color2):
        """Check if colors are monochromatic (same family)"""
        color_families = {
            'blues': ['navy', 'blue', 'royal blue', 'light blue'],
            'greys': ['black', 'charcoal', 'grey', 'light grey'],
            'browns': ['brown', 'tan', 'beige'],
            'greens': ['green', 'forest green', 'emerald'],
        }
        
        for family in color_families.values():
            if color1 in family and color2 in family:
                return True
        
        return False
    
    def has_good_contrast(self, shirt_color, pants_color):
        """Check if colors have good contrast for visual appeal"""
        light_colors = ['white', 'light blue', 'light grey', 'beige', 'tan']
        dark_colors = ['black', 'navy', 'charcoal', 'burgundy', 'forest green']
        
        shirt_light = shirt_color in light_colors
        pants_light = pants_color in light_colors
        
        shirt_dark = shirt_color in dark_colors
        pants_dark = pants_color in dark_colors
        
        # Good contrast: light shirt with dark pants or vice versa
        return (shirt_light and pants_dark) or (shirt_dark and pants_light)
    
    def get_color_personality(self, color):
        """Get personality traits associated with a color"""
        personalities = {
            'black': 'Powerful, sophisticated, authoritative',
            'navy': 'Trustworthy, professional, stable',
            'red': 'Confident, passionate, bold',
            'white': 'Clean, honest, fresh',
            'blue': 'Calm, trustworthy, reliable',
            'grey': 'Balanced, neutral, practical',
            'green': 'Natural, calming, growth-oriented',
            'brown': 'Reliable, grounded, stable',
            'burgundy': 'Refined, luxurious, mature',
            'purple': 'Creative, unique, imaginative',
        }
        
        return personalities.get(color.lower(), 'Neutral, versatile')
    
    def suggest_accent_colors(self, primary_color, secondary_color):
        """Suggest accent colors for accessories"""
        primary = primary_color.lower()
        secondary = secondary_color.lower()
        
        # Conservative, high-confidence accent suggestions
        accent_suggestions = {
            ('black', 'white'): ['red', 'silver', 'gold'],
            ('navy', 'white'): ['red', 'burgundy', 'silver'],
            ('charcoal', 'white'): ['red', 'blue', 'silver'],
            ('white', 'black'): ['red', 'blue', 'silver'],
            ('white', 'navy'): ['red', 'brown', 'gold'],
            ('navy', 'grey'): ['white', 'red', 'silver'],
        }
        
        # Check both combinations
        accents = accent_suggestions.get((primary, secondary)) or \
                 accent_suggestions.get((secondary, primary)) or \
                 ['black', 'brown', 'silver']  # safe defaults
        
        return accents
    
    def get_color_recommendations(self, occasion, season='all'):
        """Get color recommendations based on occasion and season"""
        recommendations = {
            'formal': {
                'primary': ['black', 'navy', 'charcoal'],
                'secondary': ['white', 'light grey'],
                'accent': ['red', 'burgundy', 'silver']
            },
            'business': {
                'primary': ['navy', 'charcoal', 'grey'],
                'secondary': ['white', 'light blue'],
                'accent': ['red', 'brown', 'silver']
            },
            'casual': {
                'primary': ['blue', 'green', 'brown'],
                'secondary': ['white', 'grey', 'beige'],
                'accent': ['red', 'orange', 'yellow']
            }
        }
        
        return recommendations.get(occasion, recommendations['business'])
