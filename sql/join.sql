SELECT
  Title,
  Name
FROM
  albums
  INNER JOIN artists ON artists.ArtistId = albums.ArtistId;

--   use USING in column name is same in both tables

SELECT
  Name,
  Title
FROM
  artists
  LEFT JOIN albums ON artists.ArtistId = albums.ArtistId
ORDER BY
  Name;

-- puts the artist names first and album names second

-- inner - matching records remain
-- left - vica-versa of rt 
-- rt - all records from rt + mathcing left table records remain
-- cross - every possible comination of left and rt table

SELECT author, AVG(rating) AS avg_rating
FROM books
GROUP BY author;

-- groups by the author name and then does the average

SELECT author, status, COUNT(*) AS num_books
FROM books
GROUP BY author, status;

-- groups by author name and then status, counting the number of books in each category.

-- query order

FROM (pick the table)
WHERE (filter rows)
GROUP BY (form groups)
HAVING (filter groups)
SELECT (compute output)
ORDER BY (sort)
LIMIT

-- having for using the aggregate & where can't do so

-- aggregate functions => MIN, MAX, SUM, COUNT, AVG