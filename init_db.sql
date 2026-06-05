CREATE DATABASE IF NOT EXISTS travel_planner
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE travel_planner;

CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(255) NOT NULL UNIQUE,
    hashed_password VARCHAR(255) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS activities (
    id INT AUTO_INCREMENT PRIMARY KEY,
    city VARCHAR(100) NOT NULL,
    name VARCHAR(255) NOT NULL,
    description TEXT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO activities (city, name, description) VALUES
('Paris', 'Visiter la Tour Eiffel', 'Découvrir le monument emblématique de Paris.'),
('Paris', 'Explorer le Louvre', 'Parcourir l’un des plus grands musées du monde.'),
('Paris', 'Se promener à Montmartre', 'Découvrir un quartier historique et artistique.'),

('Lisbonne', 'Découvrir la tour de Belém', 'Visiter un monument emblématique au bord du Tage.'),
('Lisbonne', 'Explorer le quartier de l’Alfama', 'Se promener dans un quartier historique aux ruelles étroites.'),
('Lisbonne', 'Prendre le tramway 28', 'Découvrir Lisbonne à bord d’un tramway historique.'),

('Berlin', 'Visiter la porte de Brandebourg', 'Découvrir l’un des monuments les plus emblématiques de Berlin.'),
('Berlin', 'Explorer l’île aux Musées', 'Visiter un ensemble de musées majeurs classés au patrimoine mondial.'),
('Berlin', 'Découvrir l’East Side Gallery', 'Observer une partie historique du mur de Berlin transformée en galerie d’art.'),

('Barcelone', 'Visiter la Sagrada Família', 'Découvrir l’une des œuvres les plus célèbres de Gaudí.'),
('Barcelone', 'Se promener sur les Ramblas', 'Explorer une avenue animée au cœur de Barcelone.'),
('Barcelone', 'Découvrir le parc Güell', 'Profiter d’un parc coloré avec une vue panoramique sur la ville.'),

('Amsterdam', 'Visiter le musée Van Gogh', 'Découvrir les œuvres majeures du peintre néerlandais.'),
('Amsterdam', 'Faire une balade sur les canaux', 'Explorer la ville depuis ses célèbres canaux.'),
('Amsterdam', 'Découvrir le quartier Jordaan', 'Se promener dans un quartier charmant avec cafés et boutiques.'),

('New York', 'Monter à l’Empire State Building', 'Profiter d’une vue spectaculaire sur Manhattan.'),
('New York', 'Se promener à Central Park', 'Découvrir un immense parc au cœur de la ville.'),
('New York', 'Visiter le Metropolitan Museum of Art', 'Explorer l’un des plus grands musées d’art du monde.'),

('Tokyo', 'Visiter le temple Sensō-ji', 'Découvrir un temple historique dans le quartier d’Asakusa.'),
('Tokyo', 'Explorer Shibuya', 'Découvrir un quartier dynamique connu pour son célèbre passage piéton.'),
('Tokyo', 'Se promener dans le parc Ueno', 'Profiter d’un grand parc avec musées, temples et espaces verts.'),

('Marrakech', 'Explorer la médina', 'Découvrir les ruelles, les souks et l’ambiance traditionnelle de Marrakech.'),
('Marrakech', 'Visiter le jardin Majorelle', 'Découvrir un jardin coloré et paisible très connu.'),
('Marrakech', 'Découvrir la place Jemaa el-Fna', 'Profiter d’une place animée avec spectacles, stands et cuisine locale.'),

('Istanbul', 'Visiter Sainte-Sophie', 'Découvrir un monument historique emblématique entre Orient et Occident.'),
('Istanbul', 'Explorer le Grand Bazar', 'Parcourir l’un des plus grands marchés couverts du monde.'),
('Istanbul', 'Faire une balade sur le Bosphore', 'Admirer la ville depuis le détroit qui sépare l’Europe et l’Asie.'),

('Rome', 'Visiter le Colisée', 'Découvrir l’un des monuments antiques les plus célèbres.'),
('Rome', 'Explorer le Vatican', 'Visiter un lieu majeur d’histoire, d’art et de culture.'),
('Rome', 'Découvrir la fontaine de Trevi', 'Admirer une fontaine emblématique de Rome.');