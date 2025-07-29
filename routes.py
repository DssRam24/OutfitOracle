import os
import json
from datetime import datetime, timedelta
from flask import render_template, request, redirect, url_for, flash, jsonify
from werkzeug.utils import secure_filename
from app import app, db
from models import ClothingItem, Outfit, OutfitRating, WeeklyPlan
from charisma_engine import CharismaEngine
from weather_service import WeatherService

# Initialize services
charisma_engine = CharismaEngine()
weather_service = WeatherService()

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    """Dashboard with confidence metrics and quick actions"""
    # Get wardrobe stats
    total_items = ClothingItem.query.count()
    shirts = ClothingItem.query.filter_by(type='shirt').count()
    pants = ClothingItem.query.filter_by(type='pants').count()
    shoes = ClothingItem.query.filter_by(type='shoes').count()
    accessories = ClothingItem.query.filter_by(type='accessory').count()
    
    # Get recent outfits with high charisma scores
    top_outfits = Outfit.query.order_by(Outfit.charisma_score.desc()).limit(3).all()
    
    # Calculate average charisma score
    avg_charisma = db.session.query(db.func.avg(Outfit.charisma_score)).scalar() or 0
    
    return render_template('index.html', 
                         total_items=total_items,
                         shirts=shirts, pants=pants, shoes=shoes, accessories=accessories,
                         top_outfits=top_outfits,
                         avg_charisma=round(avg_charisma, 1))

@app.route('/add_item', methods=['GET', 'POST'])
def add_item():
    """Add new clothing item with charisma assessment"""
    if request.method == 'POST':
        # Get form data
        name = request.form['name']
        item_type = request.form['type']
        color = request.form['color']
        season = request.form['season']
        formality = request.form['formality']
        brand = request.form.get('brand', '')
        fit_rating = int(request.form.get('fit_rating', 5))
        accessory_type = request.form.get('accessory_type', '')
        
        # Handle file upload
        image_path = None
        if 'image' in request.files:
            file = request.files['image']
            if file and file.filename != '' and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                # Add timestamp to prevent conflicts
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_')
                filename = timestamp + filename
                
                # Ensure upload directory exists
                os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
                
                file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
                image_path = f'uploads/{filename}'
        
        # Calculate color psychology score
        color_psychology_score = charisma_engine.calculate_color_psychology_score(color, item_type)
        
        # Calculate confidence boost based on various factors
        confidence_boost = charisma_engine.calculate_confidence_boost(
            color, item_type, formality, fit_rating, brand
        )
        
        # Create new clothing item
        item = ClothingItem(
            name=name,
            type=item_type,
            color=color,
            season=season,
            formality=formality,
            image_path=image_path,
            brand=brand,
            fit_rating=fit_rating,
            color_psychology_score=color_psychology_score,
            confidence_boost=confidence_boost,
            accessory_type=accessory_type if item_type == 'accessory' else None
        )
        
        db.session.add(item)
        db.session.commit()
        
        flash(f'Successfully added {name} to your wardrobe! Confidence boost: {confidence_boost}/10', 'success')
        return redirect(url_for('wardrobe'))
    
    return render_template('add_item.html')

@app.route('/wardrobe')
def wardrobe():
    """Display all clothing items with charisma insights"""
    # Get filter parameters
    item_type = request.args.get('type', 'all')
    season = request.args.get('season', 'all')
    formality = request.args.get('formality', 'all')
    
    # Build query
    query = ClothingItem.query
    
    if item_type != 'all':
        query = query.filter_by(type=item_type)
    if season != 'all':
        query = query.filter_by(season=season)
    if formality != 'all':
        query = query.filter_by(formality=formality)
    
    items = query.order_by(ClothingItem.confidence_boost.desc()).all()
    
    # Get unique values for filters
    types = db.session.query(ClothingItem.type.distinct()).all()
    seasons = db.session.query(ClothingItem.season.distinct()).all()
    formalities = db.session.query(ClothingItem.formality.distinct()).all()
    
    return render_template('wardrobe.html', 
                         items=items,
                         types=[t[0] for t in types],
                         seasons=[s[0] for s in seasons],
                         formalities=[f[0] for f in formalities],
                         current_type=item_type,
                         current_season=season,
                         current_formality=formality)

@app.route('/generate_outfit')
def generate_outfit():
    """Generate outfit with charisma optimization"""
    occasion = request.args.get('occasion', 'general')
    weather = request.args.get('weather', 'mild')
    
    # Get available items
    shirts = ClothingItem.query.filter_by(type='shirt').all()
    pants = ClothingItem.query.filter_by(type='pants').all()
    shoes = ClothingItem.query.filter_by(type='shoes').all()
    accessories = ClothingItem.query.filter_by(type='accessory').all()
    
    if not shirts or not pants:
        flash('You need at least one shirt and one pair of pants to generate an outfit!', 'warning')
        return redirect(url_for('wardrobe'))
    
    # Generate outfit using charisma engine
    outfit_combo = charisma_engine.generate_charismatic_outfit(
        shirts, pants, shoes, accessories, occasion, weather
    )
    
    if not outfit_combo:
        flash('Could not generate a suitable outfit. Try adding more items to your wardrobe!', 'warning')
        return redirect(url_for('wardrobe'))
    
    # Create outfit record
    outfit = Outfit(
        name=f"{occasion.title()} Outfit",
        occasion=occasion,
        weather_condition=weather,
        charisma_score=outfit_combo['charisma_score'],
        confidence_level=outfit_combo['confidence_level'],
        shirt_id=outfit_combo['shirt'].id,
        pants_id=outfit_combo['pants'].id,
        shoes_id=outfit_combo['shoes'].id if outfit_combo['shoes'] else None,
        accessories=outfit_combo['accessory_ids']
    )
    
    db.session.add(outfit)
    db.session.commit()
    
    return redirect(url_for('outfit_detail', outfit_id=outfit.id))

@app.route('/outfit/<int:outfit_id>')
def outfit_detail(outfit_id):
    """Display outfit with charisma analysis and styling tips"""
    outfit = Outfit.query.get_or_404(outfit_id)
    
    # Get accessories
    accessories = []
    if outfit.accessories:
        accessory_ids = outfit.accessories
        accessories = ClothingItem.query.filter(ClothingItem.id.in_(accessory_ids)).all()
    
    # Get grooming tips
    grooming_tips = charisma_engine.get_grooming_tips(outfit)
    
    # Get body language tips
    body_language_tips = charisma_engine.get_body_language_tips(outfit.confidence_level)
    
    # Get charisma breakdown
    charisma_breakdown = charisma_engine.get_charisma_breakdown(outfit)
    
    return render_template('outfit_detail.html',
                         outfit=outfit,
                         accessories=accessories,
                         grooming_tips=grooming_tips,
                         body_language_tips=body_language_tips,
                         charisma_breakdown=charisma_breakdown)

@app.route('/weekly_planner')
def weekly_planner():
    """Generate and display weekly outfit plan"""
    # Get current week
    today = datetime.now().date()
    monday = today - timedelta(days=today.weekday())
    
    # Check if we have a plan for this week
    weekly_plan = WeeklyPlan.query.filter_by(week_start=monday).first()
    
    if not weekly_plan:
        # Generate new weekly plan
        weekly_plan = charisma_engine.generate_weekly_plan(monday)
        if weekly_plan:
            db.session.add(weekly_plan)
            db.session.commit()
    
    if not weekly_plan:
        flash('Unable to generate weekly plan. Please add more clothing items to your wardrobe!', 'warning')
        return redirect(url_for('wardrobe'))
    
    # Get weather forecast
    weather_forecast = weather_service.get_weekly_forecast()
    
    # Prepare week data
    week_data = []
    days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    outfit_attrs = ['monday_outfit', 'tuesday_outfit', 'wednesday_outfit', 
                   'thursday_outfit', 'friday_outfit', 'saturday_outfit', 'sunday_outfit']
    
    for i, day in enumerate(days):
        outfit = getattr(weekly_plan, outfit_attrs[i])
        date = monday + timedelta(days=i)
        weather = weather_forecast[i] if i < len(weather_forecast) else {}
        
        week_data.append({
            'day': day,
            'date': date,
            'outfit': outfit,
            'weather': weather
        })
    
    return render_template('weekly_planner.html', 
                         week_data=week_data,
                         week_start=monday)

@app.route('/rate_outfit/<int:outfit_id>', methods=['POST'])
def rate_outfit(outfit_id):
    """Rate an outfit for future charisma improvements"""
    outfit = Outfit.query.get_or_404(outfit_id)
    
    user_rating = int(request.form['user_rating'])
    confidence_felt = int(request.form['confidence_felt'])
    compliments_received = int(request.form.get('compliments_received', 0))
    notes = request.form.get('notes', '')
    
    rating = OutfitRating(
        outfit_id=outfit_id,
        user_rating=user_rating,
        confidence_felt=confidence_felt,
        compliments_received=compliments_received,
        notes=notes
    )
    
    db.session.add(rating)
    
    # Update outfit's charisma score based on feedback
    charisma_engine.update_charisma_score(outfit, rating)
    
    db.session.commit()
    
    flash('Thank you for rating this outfit! This helps improve future recommendations.', 'success')
    return redirect(url_for('outfit_detail', outfit_id=outfit_id))

@app.route('/regenerate_weekly_plan')
def regenerate_weekly_plan():
    """Regenerate the weekly plan with new charismatic combinations"""
    today = datetime.now().date()
    monday = today - timedelta(days=today.weekday())
    
    # Delete existing plan
    existing_plan = WeeklyPlan.query.filter_by(week_start=monday).first()
    if existing_plan:
        db.session.delete(existing_plan)
    
    # Generate new plan
    weekly_plan = charisma_engine.generate_weekly_plan(monday)
    if weekly_plan:
        db.session.add(weekly_plan)
        db.session.commit()
        flash('Weekly plan regenerated with fresh charismatic combinations!', 'success')
    else:
        flash('Unable to generate new weekly plan. Please add more clothing items!', 'warning')
    
    return redirect(url_for('weekly_planner'))

@app.errorhandler(404)
def not_found_error(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return render_template('500.html'), 500
