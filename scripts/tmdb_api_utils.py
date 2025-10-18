"""
TMDB API Utility Functions
Utility functions for fetching and processing TMDB movie data
"""

import requests
import pandas as pd
import json
import os
from typing import List, Dict, Optional
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class TMDBClient:
    """Client for interacting with TMDB API"""
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv('TMDB_API_KEY')
        self.base_url = os.getenv('TMDB_BASE_URL', 'https://api.themoviedb.org/3')
        
        if not self.api_key:
            raise ValueError("TMDB API key is required")
    
    def fetch_movie_data(self, movie_id: int) -> Optional[Dict]:
        """
        Fetch detailed movie data from TMDB API including cast and crew
        
        Args:
            movie_id (int): TMDB movie ID
            
        Returns:
            dict: Movie data or None if error
        """
        url = f"{self.base_url}/movie/{movie_id}"
        credits_url = f"{self.base_url}/movie/{movie_id}/credits"
        
        params = {'api_key': self.api_key}
        
        try:
            # Fetch movie details
            response = requests.get(url, params=params)
            if response.status_code == 200:
                movie_data = response.json()
                
                # Fetch cast and crew data
                credits_response = requests.get(credits_url, params=params)
                if credits_response.status_code == 200:
                    credits_data = credits_response.json()
                    movie_data['cast'] = credits_data.get('cast', [])
                    movie_data['crew'] = credits_data.get('crew', [])
                
                return movie_data
            else:
                print(f"Error fetching movie {movie_id}: {response.status_code}")
                return None
        except Exception as e:
            print(f"Exception fetching movie {movie_id}: {e}")
            return None
    
    def fetch_multiple_movies(self, movie_ids: List[int]) -> List[Dict]:
        """
        Fetch data for multiple movies
        
        Args:
            movie_ids (List[int]): List of TMDB movie IDs
            
        Returns:
            List[Dict]: List of movie data dictionaries
        """
        movies = []
        for movie_id in movie_ids:
            print(f"Fetching movie ID: {movie_id}")
            movie_data = self.fetch_movie_data(movie_id)
            if movie_data:
                movies.append(movie_data)
        
        print(f"Successfully fetched {len(movies)} out of {len(movie_ids)} movies")
        return movies
    
    def movies_to_dataframe(self, movies: List[Dict]) -> pd.DataFrame:
        """
        Convert list of movie dictionaries to pandas DataFrame
        
        Args:
            movies (List[Dict]): List of movie data dictionaries
            
        Returns:
            pd.DataFrame: DataFrame with movie data
        """
        # Extract relevant fields and flatten complex data
        processed_movies = []
        
        for movie in movies:
            processed_movie = {
                'id': movie.get('id'),
                'title': movie.get('title'),
                'adult': movie.get('adult'),
                'backdrop_path': movie.get('backdrop_path'),
                'belongs_to_collection': movie.get('belongs_to_collection'),
                'budget': movie.get('budget'),
                'genres': movie.get('genres'),
                'homepage': movie.get('homepage'),
                'imdb_id': movie.get('imdb_id'),
                'original_language': movie.get('original_language'),
                'original_title': movie.get('original_title'),
                'overview': movie.get('overview'),
                'popularity': movie.get('popularity'),
                'poster_path': movie.get('poster_path'),
                'production_companies': movie.get('production_companies'),
                'production_countries': movie.get('production_countries'),
                'release_date': movie.get('release_date'),
                'revenue': movie.get('revenue'),
                'runtime': movie.get('runtime'),
                'spoken_languages': movie.get('spoken_languages'),
                'status': movie.get('status'),
                'tagline': movie.get('tagline'),
                'video': movie.get('video'),
                'vote_average': movie.get('vote_average'),
                'vote_count': movie.get('vote_count'),
                'cast': movie.get('cast', []),
                'crew': movie.get('crew', [])
            }
            processed_movies.append(processed_movie)
        
        return pd.DataFrame(processed_movies)

# Constants for the project
PROJECT_MOVIE_IDS = [0, 299534, 19995, 140607, 299536, 597, 135397, 
                    420818, 24428, 168259, 99861, 284054, 12445,
                    181808, 330457, 351286, 109445, 321612, 260513]

def main():
    """Test the TMDB client"""
    try:
        client = TMDBClient()
        print("TMDB Client initialized successfully")
        
        # Test with a single movie
        test_movie = client.fetch_movie_data(299534)  # Avatar: The Way of Water
        if test_movie:
            print(f"Test successful: {test_movie['title']}")
        else:
            print("Test failed")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()