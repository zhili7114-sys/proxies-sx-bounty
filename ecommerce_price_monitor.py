#!/usr/bin/env python3
"""
E-commerce Price Monitor - Proxies.sx Bounty Service
监控电商平台产品价格变化

功能：
1. 输入产品 URL 列表
2. 定期检查价格
3. 记录价格变化
4. 输出价格报告

使用 Playwright MCP 进行价格抓取
"""

import json
import asyncio
import time
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Optional
from dataclasses import dataclass

@dataclass
class PriceRecord:
    """价格记录"""
    product_name: str
    url: str
    price: float
    currency: str
    checked_at: str
    source: str

class EcommercePriceMonitor:
    """电商价格监控器"""
    
    def __init__(self, output_dir: str = "output"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        self.price_history: Dict[str, List[PriceRecord]] = {}
    
    async def monitor_prices(
        self,
        products: List[Dict],
        check_interval: int = 3600  # 默认1小时
    ) -> Dict:
        """
        监控产品价格
        
        Args:
            products: 产品列表 [{'name': '产品名', 'url': '产品URL'}]
            check_interval: 检查间隔（秒）
        
        Returns:
            价格监控报告
        """
        print(f"[Price Monitor] 开始监控 {len(products)} 个产品")
        
        results = []
        
        for product in products:
            print(f"\n[监控] 产品: {product['name']}")
            
            # 检查当前价格
            price_data = await self._check_price(product['url'])
            
            if price_data:
                record = PriceRecord(
                    product_name=product['name'],
                    url=product['url'],
                    price=price_data['price'],
                    currency=price_data['currency'],
                    checked_at=datetime.now().isoformat(),
                    source=price_data['source']
                )
                
                # 记录历史
                if product['url'] not in self.price_history:
                    self.price_history[product['url']] = []
                self.price_history[product['url']].append(record)
                
                # 计算价格变化
                change = self._calculate_price_change(product['url'])
                
                results.append({
                    'product': product['name'],
                    'url': product['url'],
                    'current_price': record.price,
                    'currency': record.currency,
                    'price_change': change,
                    'checked_at': record.checked_at
                })
                
                print(f"  [价格] {record.price} {record.currency}")
                if change:
                    print(f"  [变化] {change['change']} ({change['percent']}%)")
            
            # 避免频繁请求
            time.sleep(2)
        
        # 生成报告
        report = {
            'monitoring_at': datetime.now().isoformat(),
            'products_count': len(products),
            'results': results,
            'summary': self._generate_summary(results)
        }
        
        # 保存报告
        self._save_report(report)
        
        return report
    
    async def _check_price(self, url: str) -> Optional[Dict]:
        """
        检查单个产品的价格
        
        TODO: 使用 Playwright MCP 抓取价格
        
        Returns:
            {'price': float, 'currency': str, 'source': str}
        """
        print(f"  [抓取] URL: {url}")
        
        # 实际实现步骤：
        # 1. 使用 Playwright MCP 打开 URL
        # 2. 使用 CSS 选择器定位价格元素
        # 3. 提取价格文本
        # 4. 解析价格和货币
        
        # 常见电商平台价格选择器：
        # - Amazon: '.a-price-whole'
        # - eBay: '.x-price-primary'
        # - 淘宝/天猫: 需要特殊处理（动态加载）
        # - 京东: '.price'
        
        # TODO: 集成 Playwright MCP
        # 当前版本：框架代码
        
        # 模拟返回
        import random
        return {
            'price': round(random.uniform(10, 500), 2),
            'currency': 'USD',
            'source': 'mock'
        }
    
    def _calculate_price_change(self, url: str) -> Optional[Dict]:
        """计算价格变化"""
        history = self.price_history.get(url, [])
        
        if len(history) < 2:
            return None
        
        latest = history[-1].price
        previous = history[-2].price
        
        change = latest - previous
        percent = (change / previous) * 100 if previous > 0 else 0
        
        return {
            'previous': previous,
            'current': latest,
            'change': round(change, 2),
            'percent': round(percent, 2)
        }
    
    def _generate_summary(self, results: List[Dict]) -> Dict:
        """生成摘要"""
        prices = [r['current_price'] for r in results]
        changes = [r['price_change'] for r in results if r['price_change']]
        
        return {
            'average_price': sum(prices) / len(prices) if prices else 0,
            'total_products': len(results),
            'price_changes_detected': len(changes),
            'price_increases': len([c for c in changes if c['change'] > 0]),
            'price_decreases': len([c for c in changes if c['change'] < 0])
        }
    
    def _save_report(self, report: Dict):
        """保存报告"""
        filename = f"price_monitor_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        filepath = self.output_dir / filename
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
        
        print(f"\n[保存] 报告已保存: {filepath}")


def main():
    """主函数"""
    monitor = EcommercePriceMonitor()
    
    # 示例产品列表
    products = [
        {
            'name': 'Python Web Scraping Book',
            'url': 'https://www.amazon.com/example-product-1'
        },
        {
            'name': 'Programming Course',
            'url': 'https://www.udemy.com/example-course'
        },
        {
            'name': 'Tech gadget',
            'url': 'https://www.ebay.com/example-item'
        }
    ]
    
    # 运行监控
    async def run():
        report = await monitor.monitor_prices(products)
        
        print("\n" + "=" * 60)
        print("E-commerce Price Monitor - 完成")
        print("=" * 60)
        print(json.dumps(report['summary'], indent=2))
    
    asyncio.run(run())


if __name__ == "__main__":
    main()