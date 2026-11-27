def category(aqi):
    return next(label for limit,label in [(50,'Good'),(100,'Moderate'),(150,'Unhealthy for sensitive groups'),(200,'Unhealthy'),(300,'Very unhealthy'),(500,'Hazardous'),(float('inf'),'Beyond scale')] if aqi<=limit)

def impact(km,days,vehicle,households=1):
    distance=km*days*households
    return distance, distance*{'Petrol car':.18,'Diesel car':.17,'Two-wheeler':.06}.get(vehicle,0)

def plan(aqi,family,vehicle,purifier,budget):
    return [
    ('Morning','Move strenuous exercise to a cleaner indoor space' if aqi>100 else 'Choose a low-traffic exercise route','Limits inhaled pollution during exercise.'),
    ('Commute','Combine or eliminate nonessential trips; use remote work or shared transit where practical','Avoids vehicle kilometres and associated combustion emissions.'),
    ('Home','Use kitchen exhaust outdoors; damp dust and avoid incense and indoor smoke','Reduces indoor particle sources.'),
    ('Family','Prioritise cleaner indoor recreation and minimise prolonged outdoor exertion' if aqi>150 else 'Check local conditions before outdoor recreation','Especially important for children, older adults and people with heart or lung conditions.'),
    ('Evening','Run a correctly sized particle air cleaner' if purifier else 'Consider a correctly sized HEPA cleaner if affordable; otherwise prioritise smoke-free rooms and damp cleaning','Reduces airborne particles or their sources. Ventilate when outdoor conditions improve; never block combustion ventilation.')]
