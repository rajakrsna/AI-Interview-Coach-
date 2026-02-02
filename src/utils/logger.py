"""
Interview Coach AI - Logging Configuration

Centralized logging setup and configuration.
Author: Krishna M.R
"""

import sys
from pathlib import Path
from loguru import logger

from src.config import get_app_config


def setup_logging() -> None:
    """
    Configure application logging with appropriate levels and formats.
    """
    config = get_app_config()
    
    # Remove default logger
    logger.remove()
    
    # Console logging with colors
    logger.add(
        sys.stderr,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
               "<level>{level: <8}</level> | "
               "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - "
               "<level>{message}</level>",
        level="INFO",
        colorize=True
    )
    
    # File logging
    logs_dir = config["logs_dir"]
    logs_dir.mkdir(exist_ok=True)
    
    logger.add(
        logs_dir / "interview_coach.log",
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
        level="DEBUG",
        rotation="10 MB",
        retention="7 days",
        compression="zip"
    )
    
    logger.info("Logging system initialized")


def get_logger(name: str):
    """
    Get a logger instance for a specific module.
    
    Args:
        name: Module name for the logger
        
    Returns:
        Logger instance
    """
    return logger.bind(name=name)