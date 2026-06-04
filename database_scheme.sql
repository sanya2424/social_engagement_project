


CREATE DATABASE IF NOT EXISTS social_engagement_project;
USE social_engagement_project;

CREATE TABLE IF NOT EXISTS cleaned_social_posts (
    post_id VARCHAR(100),
    platform VARCHAR(100),
    content_type VARCHAR(100),
    category VARCHAR(100),
    likes INT,
    comments INT,
    shares INT,
    saves INT,
    views INT,
    total_engagement INT,
    engagement_rate_calculated FLOAT,
    viral_coefficient FLOAT,
    relatability_tag VARCHAR(50),
    predicted_viral INT
);