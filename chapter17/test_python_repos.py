import pytest
import python_repos as pr
import requests

def test_api_call():
    """Test that the API call returns a successful response."""
    url = "https://api.github.com/search/repositories"
    url += "?q=language:python+sort:stars+stars:>10000"
    
    headers = {"Accept": "application/vnd.github.v3+json"}
    r = requests.get(url, headers=headers)
    
    assert r.status_code == 200

def test_repository_data():
    """Test that we're getting repository data in the expected format."""
    url = "https://api.github.com/search/repositories"
    url += "?q=language:python+sort:stars+stars:>10000"
    
    headers = {"Accept": "application/vnd.github.v3+json"}
    r = requests.get(url, headers=headers)
    response_dict = r.json()
    
    # Check that we have the main keys we expect
    assert 'items' in response_dict
    assert 'total_count' in response_dict
    
    # Check that we got some repositories
    assert len(response_dict['items']) > 0
    
    # Check structure of first repository
    first_repo = response_dict['items'][0]
    expected_keys = ['name', 'html_url', 'stargazers_count', 'owner', 'description']
    for key in expected_keys:
        assert key in first_repo
    
    # Check that owner has login information
    assert 'login' in first_repo['owner']

def test_popular_repositories():
    """Test that the repositories returned have many stars."""
    url = "https://api.github.com/search/repositories"
    url += "?q=language:python+sort:stars+stars:>10000"
    
    headers = {"Accept": "application/vnd.github.v3+json"}
    r = requests.get(url, headers=headers)
    response_dict = r.json()
    
    # Check that repositories have the expected minimum stars
    for repo in response_dict['items']:
        assert repo['stargazers_count'] > 10000

if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__])