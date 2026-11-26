SELECT movies.title FROM movies
WHERE movies.id IN (SELECT stars.movie_id FROM stars JOIN people ON people.id = stars.person_id
                    WHERE people.name = 'Bradley Cooper')
  AND movies.id IN (SELECT stars.movie_id FROM stars JOIN people ON people.id = stars.person_id
                    WHERE people.name = 'Jennifer Lawrence');
