#!/usr/bin/env python3
"""Test script for the EPUB Upload & Validator Microservice API."""

import argparse
import os
import sys
from pathlib import Path

import requests


def upload_epub(file_path, api_url, token=None):
    """
    Upload an EPUB file to the API.
    
    Args:
        file_path: Path to the EPUB file
        api_url: Base URL of the API
        token: Optional API token for authentication
        
    Returns:
        API response
    """
    # Check if file exists
    if not os.path.exists(file_path):
        print(f"Error: File not found: {file_path}")
        sys.exit(1)
    
    # Check if file is an EPUB
    if not file_path.lower().endswith('.epub'):
        print(f"Error: File must have .epub extension: {file_path}")
        sys.exit(1)
    
    # Prepare the request
    url = f"{api_url.rstrip('/')}/upload"
    headers = {}
    
    if token:
        headers["Authorization"] = f"Bearer {token}"
    
    # Upload the file
    print(f"Uploading {file_path} to {url}...")
    
    try:
        with open(file_path, 'rb') as f:
            files = {'file': (os.path.basename(file_path), f, 'application/epub+zip')}
            response = requests.post(url, files=files, headers=headers)
        
        # Check the response
        if response.status_code == 200:
            result = response.json()
            print("\nUpload successful!")
            print(f"Filename: {result['filename']}")
            print(f"Size: {result['bytes']} bytes")
            print(f"Path: {result['path']}")
            
            # Check Audiobookshelf rescan status
            abs_rescan = result.get('abs_rescan', {})
            if abs_rescan.get('success'):
                print(f"Audiobookshelf rescan: {abs_rescan['message']}")
            else:
                print(f"Audiobookshelf rescan: {abs_rescan.get('message', 'Not configured')}")
            
            return result
        else:
            print(f"\nError: HTTP {response.status_code}")
            try:
                error = response.json()
                print(f"Detail: {error.get('detail', 'Unknown error')}")
            except Exception:
                print(f"Response: {response.text}")
            
            sys.exit(1)
    
    except requests.RequestException as e:
        print(f"\nError connecting to API: {str(e)}")
        sys.exit(1)
    
    except Exception as e:
        print(f"\nUnexpected error: {str(e)}")
        sys.exit(1)


def check_health(api_url):
    """
    Check the health of the API.
    
    Args:
        api_url: Base URL of the API
        
    Returns:
        API response
    """
    url = f"{api_url.rstrip('/')}/health"
    
    try:
        response = requests.get(url)
        
        if response.status_code == 200:
            result = response.json()
            print(f"API health: {result.get('status', 'unknown')}")
            return result
        else:
            print(f"Error: HTTP {response.status_code}")
            sys.exit(1)
    
    except requests.RequestException as e:
        print(f"Error connecting to API: {str(e)}")
        sys.exit(1)


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description="Test the EPUB Upload & Validator API")
    parser.add_argument("--url", default="http://localhost:8080", help="API base URL")
    parser.add_argument("--token", help="API token for authentication")
    
    subparsers = parser.add_subparsers(dest="command", help="Command to run")
    
    # Upload command
    upload_parser = subparsers.add_parser("upload", help="Upload an EPUB file")
    upload_parser.add_argument("file", help="Path to the EPUB file")
    
    # Health command
    subparsers.add_parser("health", help="Check API health")
    
    args = parser.parse_args()
    
    if args.command == "upload":
        upload_epub(args.file, args.url, args.token)
    elif args.command == "health":
        check_health(args.url)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
