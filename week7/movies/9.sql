SELECT people.name FROM people
WHERE EXISTS (SELECT 1 FROM stars JOIN movies ON movies.id = stars.movie_id
              WHERE stars.person_id = people.id AND movies.year = 2004)
ORDER BY people.birth;
