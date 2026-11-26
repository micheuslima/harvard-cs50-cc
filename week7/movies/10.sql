SELECT people.name FROM people
WHERE EXISTS (SELECT 1 FROM directors JOIN ratings ON ratings.movie_id = directors.movie_id
              WHERE directors.person_id = people.id AND ratings.rating >= 9.0);
