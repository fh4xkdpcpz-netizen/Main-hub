"""Main crypto scanner engine"""
import logging
import time
from typing import Dict, List
from datetime import datetime
from data.fetcher import DataFetcher
from analysis.breakout_detector import BreakoutDetector
from config.settings import settings

logger = logging.getLogger("crypto_scanner")

class CryptoBreakoutScanner:
    """Main scanner for detecting cryptocurrency breakouts"""
    
    def __init__(self):
        """Initialize the scanner"""
        exchange_config = settings.get_exchange_config()
        
        self.fetcher = DataFetcher(
            exchange_name=exchange_config.get('name', 'binance'),
            api_key=exchange_config.get('api_key', ''),
            api_secret=exchange_config.get('api_secret', ''),
            testnet=exchange_config.get('testnet', False)
        )
        
        analysis_config = settings.get_analysis_config()
        self.detector = BreakoutDetector(analysis_config)
        
        self.trading_pairs = settings.get_trading_pairs()
        self.timeframes = settings.get_timeframes()
        self.breakout_results = []
        
        logger.info(f"Scanner initialized with {len(self.trading_pairs)} trading pairs")
    
    def scan_pair(self, symbol: str, timeframe: str = '1h', limit: int = 100) -> Dict:
        """
        Scan a single trading pair for breakouts
        
        Args:
            symbol: Trading pair (e.g., 'BTC/USDT')
            timeframe: Timeframe for analysis
            limit: Number of candles to fetch
            
        Returns:
            Analysis results
        """
        try:
            logger.info(f"Scanning {symbol} {timeframe}")
            
            # Fetch OHLCV data
            df = self.fetcher.fetch_ohlcv(symbol, timeframe, limit)
            
            if df is None or len(df) == 0:
                logger.warning(f"No data fetched for {symbol}")
                return None
            
            # Analyze for breakouts
            analysis = self.detector.analyze_breakout(df, symbol, timeframe)
            
            return analysis
            
        except Exception as e:
            logger.error(f"Error scanning {symbol} {timeframe}: {str(e)}")
            return None
    
    def scan_all_pairs(self) -> List[Dict]:
        """
        Scan all configured trading pairs
        
        Returns:
            List of analysis results
        """
        results = []
        
        for symbol in self.trading_pairs:
            for timeframe in self.timeframes:
                result = self.scan_pair(symbol, timeframe)
                if result:
                    results.append(result)
                    
                    # Check if breakout was detected
                    if result.get('overall_breakout'):
                        logger.warning(f"🚀 BREAKOUT DETECTED: {symbol} {timeframe}")
                        self.breakout_results.append(result)
                
                # Rate limiting
                time.sleep(0.1)
        
        return results
    
    def filter_breakouts(self, results: List[Dict]) -> List[Dict]:
        """
        Filter results to show only breakouts
        
        Args:
            results: List of analysis results
            
        Returns:
            List of breakout results
        """
        return [r for r in results if r and r.get('overall_breakout')]
    
    def format_result(self, analysis: Dict) -> str:
        """
        Format analysis result for display
        
        Args:
            analysis: Analysis dictionary
            
        Returns:
            Formatted string
        """
        output = f"\n{'='*60}\n"
        output += f"Symbol: {analysis['symbol']} | Timeframe: {analysis['timeframe']}\n"
        output += f"Price: ${analysis['current_price']:.8f}\n"
        output += f"Time: {analysis['timestamp']}\n"
        output += f"Overall Breakout: {'✓ YES' if analysis['overall_breakout'] else '✗ NO'}\n"
        output += f"Signals Detected: {analysis['signal_count']}/{analysis['total_methods']}\n"
        
        # Detailed signals
        output += f"\nDetailed Analysis:\n"
        output += "-" * 60 + "\n"
        
        for signal_name, signal_data in analysis['signals'].items():
            status = "✓" if signal_data.get('breakout') else "✗"
            output += f"{status} {signal_name.upper()}: {signal_data.get('reason', 'N/A')}\n"
            
            if signal_name == 'resistance' and signal_data.get('breakout'):
                output += f"  → Breakout: {signal_data.get('breakout_percent', 0):.2f}% above ${signal_data.get('resistance_level', 0):.2f}\n"
            
            elif signal_name == 'volume' and signal_data.get('breakout'):
                output += f"  → Volume: {signal_data.get('volume_multiplier', 0):.2f}x average\n"
            
            elif signal_name == 'patterns' and signal_data.get('patterns_detected'):
                output += f"  → Patterns: {', '.join([p['type'] for p in signal_data['patterns_detected']])}\n"
        
        output += f"{'='*60}\n"
        
        return output
    
    def run(self, interval: int = 300, continuous: bool = False):
        """
        Run the scanner
        
        Args:
            interval: Scan interval in seconds (default: 5 minutes)
            continuous: Run continuously or single scan
        """
        logger.info("Starting crypto breakout scanner")
        
        try:
            if continuous:
                while True:
                    logger.info(f"Scan started at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
                    
                    results = self.scan_all_pairs()
                    breakouts = self.filter_breakouts(results)
                    
                    if breakouts:
                        logger.warning(f"Found {len(breakouts)} breakout(s)!")
                        for breakout in breakouts:
                            print(self.format_result(breakout))
                    else:
                        logger.info("No breakouts detected in this scan")
                    
                    logger.info(f"Waiting {interval} seconds until next scan...")
                    time.sleep(interval)
            else:
                # Single scan
                logger.info(f"Performing single scan at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
                
                results = self.scan_all_pairs()
                breakouts = self.filter_breakouts(results)
                
                if breakouts:
                    logger.warning(f"Found {len(breakouts)} breakout(s)!")
                    for breakout in breakouts:
                        print(self.format_result(breakout))
                else:
                    logger.info("No breakouts detected")
                
                return results
        
        except KeyboardInterrupt:
            logger.info("Scanner stopped by user")
        except Exception as e:
            logger.error(f"Scanner error: {str(e)}")
