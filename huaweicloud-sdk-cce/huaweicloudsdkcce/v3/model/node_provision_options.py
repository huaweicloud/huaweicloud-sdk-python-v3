# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class NodeProvisionOptions:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'allocation_strategy': 'str',
        'available_zones': 'list[str]',
        'flavors': 'list[str]'
    }

    attribute_map = {
        'allocation_strategy': 'allocationStrategy',
        'available_zones': 'availableZones',
        'flavors': 'flavors'
    }

    def __init__(self, allocation_strategy=None, available_zones=None, flavors=None):
        r"""NodeProvisionOptions

        The model defined in huaweicloud sdk

        :param allocation_strategy: **参数解释**： 多规格实例分配策略。当配置了多个规格时，弹性伸缩（AS）服务根据该策略选择实际创建的实例规格。 **约束限制**： 不涉及 **取值范围**： - capacity-optimized-prioritized：在规格容量满足范围内按用户指定的规格列表顺序排序，适用于竞价计费模式。 - price-capacity-optimized：按规格容量+价格数据排序，适用于竞价计费模式。 - capacity-optimized：按规格容量排序，适用于竞价计费模式。 - lowest-price：按规格价格排序，适用于竞价/按需计费模式。 - prioritized：按用户指定的规格列表顺序排序，适用于按需计费模式。  **默认取值**： 竞价计费时默认为lowest-price；按需计费时默认为prioritized。
        :type allocation_strategy: str
        :param available_zones: **参数解释**： 待创建节点可用的可用区列表，弹性伸缩（AS）服务将从该列表中为每个实例选择合适的可用区。 **约束限制**： - 至少需要指定1个可用区 - 当集群为分布式集群时，所选可用区必须归属于当前分区（partition）。  **取值范围**： [CCE支持的可用区请参考[地区和终端节点](https://console.huaweicloud.com/apiexplorer/#/endpoint/CCE)。](tag:hws) [CCE支持的可用区请参考[地区和终端节点](https://console-intl.huaweicloud.com/apiexplorer/#/endpoint/CCE)。](tag:hws_hk) **默认取值**： 不涉及
        :type available_zones: list[str]
        :param flavors: **参数解释**： 待创建节点可用的规格列表，弹性伸缩（AS）服务将从该列表中为每个实例选择合适的规格。 **约束限制**： - 数量为1~10。 - 不支持按需计费规格和竞价计费规格混用 - 不支持x86和ARM规格混用 - 不支持裸金属服务器 BMS 规格  **取值范围**： 不涉及 **默认取值**： 不涉及
        :type flavors: list[str]
        """
        
        

        self._allocation_strategy = None
        self._available_zones = None
        self._flavors = None
        self.discriminator = None

        if allocation_strategy is not None:
            self.allocation_strategy = allocation_strategy
        self.available_zones = available_zones
        self.flavors = flavors

    @property
    def allocation_strategy(self):
        r"""Gets the allocation_strategy of this NodeProvisionOptions.

        **参数解释**： 多规格实例分配策略。当配置了多个规格时，弹性伸缩（AS）服务根据该策略选择实际创建的实例规格。 **约束限制**： 不涉及 **取值范围**： - capacity-optimized-prioritized：在规格容量满足范围内按用户指定的规格列表顺序排序，适用于竞价计费模式。 - price-capacity-optimized：按规格容量+价格数据排序，适用于竞价计费模式。 - capacity-optimized：按规格容量排序，适用于竞价计费模式。 - lowest-price：按规格价格排序，适用于竞价/按需计费模式。 - prioritized：按用户指定的规格列表顺序排序，适用于按需计费模式。  **默认取值**： 竞价计费时默认为lowest-price；按需计费时默认为prioritized。

        :return: The allocation_strategy of this NodeProvisionOptions.
        :rtype: str
        """
        return self._allocation_strategy

    @allocation_strategy.setter
    def allocation_strategy(self, allocation_strategy):
        r"""Sets the allocation_strategy of this NodeProvisionOptions.

        **参数解释**： 多规格实例分配策略。当配置了多个规格时，弹性伸缩（AS）服务根据该策略选择实际创建的实例规格。 **约束限制**： 不涉及 **取值范围**： - capacity-optimized-prioritized：在规格容量满足范围内按用户指定的规格列表顺序排序，适用于竞价计费模式。 - price-capacity-optimized：按规格容量+价格数据排序，适用于竞价计费模式。 - capacity-optimized：按规格容量排序，适用于竞价计费模式。 - lowest-price：按规格价格排序，适用于竞价/按需计费模式。 - prioritized：按用户指定的规格列表顺序排序，适用于按需计费模式。  **默认取值**： 竞价计费时默认为lowest-price；按需计费时默认为prioritized。

        :param allocation_strategy: The allocation_strategy of this NodeProvisionOptions.
        :type allocation_strategy: str
        """
        self._allocation_strategy = allocation_strategy

    @property
    def available_zones(self):
        r"""Gets the available_zones of this NodeProvisionOptions.

        **参数解释**： 待创建节点可用的可用区列表，弹性伸缩（AS）服务将从该列表中为每个实例选择合适的可用区。 **约束限制**： - 至少需要指定1个可用区 - 当集群为分布式集群时，所选可用区必须归属于当前分区（partition）。  **取值范围**： [CCE支持的可用区请参考[地区和终端节点](https://console.huaweicloud.com/apiexplorer/#/endpoint/CCE)。](tag:hws) [CCE支持的可用区请参考[地区和终端节点](https://console-intl.huaweicloud.com/apiexplorer/#/endpoint/CCE)。](tag:hws_hk) **默认取值**： 不涉及

        :return: The available_zones of this NodeProvisionOptions.
        :rtype: list[str]
        """
        return self._available_zones

    @available_zones.setter
    def available_zones(self, available_zones):
        r"""Sets the available_zones of this NodeProvisionOptions.

        **参数解释**： 待创建节点可用的可用区列表，弹性伸缩（AS）服务将从该列表中为每个实例选择合适的可用区。 **约束限制**： - 至少需要指定1个可用区 - 当集群为分布式集群时，所选可用区必须归属于当前分区（partition）。  **取值范围**： [CCE支持的可用区请参考[地区和终端节点](https://console.huaweicloud.com/apiexplorer/#/endpoint/CCE)。](tag:hws) [CCE支持的可用区请参考[地区和终端节点](https://console-intl.huaweicloud.com/apiexplorer/#/endpoint/CCE)。](tag:hws_hk) **默认取值**： 不涉及

        :param available_zones: The available_zones of this NodeProvisionOptions.
        :type available_zones: list[str]
        """
        self._available_zones = available_zones

    @property
    def flavors(self):
        r"""Gets the flavors of this NodeProvisionOptions.

        **参数解释**： 待创建节点可用的规格列表，弹性伸缩（AS）服务将从该列表中为每个实例选择合适的规格。 **约束限制**： - 数量为1~10。 - 不支持按需计费规格和竞价计费规格混用 - 不支持x86和ARM规格混用 - 不支持裸金属服务器 BMS 规格  **取值范围**： 不涉及 **默认取值**： 不涉及

        :return: The flavors of this NodeProvisionOptions.
        :rtype: list[str]
        """
        return self._flavors

    @flavors.setter
    def flavors(self, flavors):
        r"""Sets the flavors of this NodeProvisionOptions.

        **参数解释**： 待创建节点可用的规格列表，弹性伸缩（AS）服务将从该列表中为每个实例选择合适的规格。 **约束限制**： - 数量为1~10。 - 不支持按需计费规格和竞价计费规格混用 - 不支持x86和ARM规格混用 - 不支持裸金属服务器 BMS 规格  **取值范围**： 不涉及 **默认取值**： 不涉及

        :param flavors: The flavors of this NodeProvisionOptions.
        :type flavors: list[str]
        """
        self._flavors = flavors

    def to_dict(self):
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, NodeProvisionOptions):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
