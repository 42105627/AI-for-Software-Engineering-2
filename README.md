
SDG 11: Sustainable Cities and Communities
Problem: Identify and analyze urban traffic congestion and pollution hotspots.
1. SDG & Problem
SDG Chosen: SDG 11 – Sustainable Cities and Communities
Specific Problem: Urban traffic congestion and air pollution
Goal: Use machine learning to cluster locations based on traffic volume and pollution data to identify critical hotspots.
 2. ML Approach
Type: Unsupervised Learning
Method Used: K-Means Clustering
Why: No labels are available; we want to group areas with similar congestion/pollution levels for city planning.
 
 3. Dataset & Tools
Datasets Used:
Traffic Data: Metro Interstate Traffic Volume
Air Quality Data: OpenAQ Dataset
Tools:
Python 3
Jupyter Notebook
Scikit-learn
Pandas
Seaborn / Matplotlib for plotting
Folium for map visualization (optional)

 Ethical Reflection
 Ethical Considerations:
Bias in Data Collection: Sensors may be concentrated in wealthier or central areas, ignoring low-income regions.
Access & Equity: If used for policymaking, the model must ensure underrepresented areas are not neglected.
Positive Impact: Identifying pollution and congestion hotspots can inform sustainable urban planning — reducing emissions and improving public health.

 Final Report (1-page Summary)
Title:
K-Means Clustering for Urban Traffic Congestion and Pollution Hotspot Detection
SDG Addressed:
SDG 11 – Sustainable Cities and Communities
Problem:
Urban areas suffer from traffic congestion and poor air quality. Identifying hotspots can help urban planners prioritize sustainable infrastructure improvements.
ML Approach:
Used unsupervised learning (K-Means Clustering) to analyze traffic volume and air quality (NO2 and PM2.5). Clustered urban time periods into 3 groups representing different levels of congestion and pollution.
Results:
Identified 3 distinct clusters: low, medium, and high congestion/pollution.
Silhouette Score: ~0.61, indicating decent clustering structure.
Visualizations show high correlation between traffic and pollution.
Ethical Considerations:
Sensor bias may underrepresent marginalized neighborhoods.
Data-driven urban planning must prioritize equity.
Results can support fairer and greener city policy.


 Presentation (5-Minute Demo)
Slide 1 – Introduction
“Our project addresses SDG 11: Sustainable Cities and Communities.”
“We used machine learning to identify traffic and air pollution hotspots.”

Slide 2 – Dataset & Tools
“We used traffic data from Kaggle and pollution data from OpenAQ.”
“Python, Scikit-learn, and Pandas were used for analysis.”
Slide 3 – ML Approach
“We applied K-Means Clustering to group similar time periods based on traffic and pollution data.”
Slide 4 – Results
“3 clusters emerged, with distinct pollution and traffic levels.”
“Silhouette Score: 0.61. Visualizations show clear separations.”
Slide 5 – Ethics & Impact
“Bias in data can impact fairness — not all regions are equally represented.”
“Still, this method can guide targeted infrastructure improvements.”
