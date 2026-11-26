WITH bacon AS (SELECT id FROM people WHERE name = 'Kevin Bacon' AND birth = 1958)
SELECT people.name FROM people
WHERE people.id NOT IN (SELECT id FROM bacon)
  AND EXISTS (SELECT 1 FROM stars AS colleague JOIN stars AS credit ON credit.movie_id = colleague.movie_id
              WHERE colleague.person_id = people.id AND credit.person_id IN (SELECT id FROM bacon));
