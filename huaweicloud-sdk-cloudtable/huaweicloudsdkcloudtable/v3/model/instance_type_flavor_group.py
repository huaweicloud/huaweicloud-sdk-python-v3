# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class InstanceTypeFlavorGroup:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'instance_type': 'str',
        'instance_num_range': 'str',
        'volume_types': 'list[VolumeTypeDetail]',
        'flavors': 'list[FlavorDetail]'
    }

    attribute_map = {
        'instance_type': 'instance_type',
        'instance_num_range': 'instance_num_range',
        'volume_types': 'volume_types',
        'flavors': 'flavors'
    }

    def __init__(self, instance_type=None, instance_num_range=None, volume_types=None, flavors=None):
        r"""InstanceTypeFlavorGroup

        The model defined in huaweicloud sdk

        :param instance_type: **参数解释**：节点类型，与创建集群请求中 cluster_instance_info.instance_type 取值一致。 **约束限制**：不涉及。 **取值范围**：hbase 为 hmaster、regionserver；doris 与 starrocks 为 frontend、backend； clickhouse 为 server、zookeeper。 **默认取值**：不涉及。
        :type instance_type: str
        :param instance_num_range: **参数解释**：该节点类型可创建的节点数量范围，与创建集群请求中 cluster_instance_info.instance_num 对应。 **约束限制**：不涉及。范围由引擎的副本与集群规模规则决定，实际可创建数量还受租户配额限制。 **取值范围**：形如 3-100 的区间字符串。 **默认取值**：不涉及。
        :type instance_num_range: str
        :param volume_types: **参数解释**：该节点类型可选的磁盘类型列表，每种类型带有各可用区的售卖状态。 **约束限制**：不涉及。不同节点类型可选的磁盘类型可能不同，例如 clickhouse 的 zookeeper 节点仅支持部分磁盘类型。 **取值范围**：数组元素个数 0-32。 **默认取值**：不涉及，无可用磁盘类型时返回空数组。
        :type volume_types: list[:class:`huaweicloudsdkcloudtable.v3.VolumeTypeDetail`]
        :param flavors: **参数解释**：该节点类型下的规格列表。 **约束限制**：不涉及。 **取值范围**：数组元素个数 0-1024。 **默认取值**：不涉及。
        :type flavors: list[:class:`huaweicloudsdkcloudtable.v3.FlavorDetail`]
        """
        
        

        self._instance_type = None
        self._instance_num_range = None
        self._volume_types = None
        self._flavors = None
        self.discriminator = None

        self.instance_type = instance_type
        self.instance_num_range = instance_num_range
        self.volume_types = volume_types
        self.flavors = flavors

    @property
    def instance_type(self):
        r"""Gets the instance_type of this InstanceTypeFlavorGroup.

        **参数解释**：节点类型，与创建集群请求中 cluster_instance_info.instance_type 取值一致。 **约束限制**：不涉及。 **取值范围**：hbase 为 hmaster、regionserver；doris 与 starrocks 为 frontend、backend； clickhouse 为 server、zookeeper。 **默认取值**：不涉及。

        :return: The instance_type of this InstanceTypeFlavorGroup.
        :rtype: str
        """
        return self._instance_type

    @instance_type.setter
    def instance_type(self, instance_type):
        r"""Sets the instance_type of this InstanceTypeFlavorGroup.

        **参数解释**：节点类型，与创建集群请求中 cluster_instance_info.instance_type 取值一致。 **约束限制**：不涉及。 **取值范围**：hbase 为 hmaster、regionserver；doris 与 starrocks 为 frontend、backend； clickhouse 为 server、zookeeper。 **默认取值**：不涉及。

        :param instance_type: The instance_type of this InstanceTypeFlavorGroup.
        :type instance_type: str
        """
        self._instance_type = instance_type

    @property
    def instance_num_range(self):
        r"""Gets the instance_num_range of this InstanceTypeFlavorGroup.

        **参数解释**：该节点类型可创建的节点数量范围，与创建集群请求中 cluster_instance_info.instance_num 对应。 **约束限制**：不涉及。范围由引擎的副本与集群规模规则决定，实际可创建数量还受租户配额限制。 **取值范围**：形如 3-100 的区间字符串。 **默认取值**：不涉及。

        :return: The instance_num_range of this InstanceTypeFlavorGroup.
        :rtype: str
        """
        return self._instance_num_range

    @instance_num_range.setter
    def instance_num_range(self, instance_num_range):
        r"""Sets the instance_num_range of this InstanceTypeFlavorGroup.

        **参数解释**：该节点类型可创建的节点数量范围，与创建集群请求中 cluster_instance_info.instance_num 对应。 **约束限制**：不涉及。范围由引擎的副本与集群规模规则决定，实际可创建数量还受租户配额限制。 **取值范围**：形如 3-100 的区间字符串。 **默认取值**：不涉及。

        :param instance_num_range: The instance_num_range of this InstanceTypeFlavorGroup.
        :type instance_num_range: str
        """
        self._instance_num_range = instance_num_range

    @property
    def volume_types(self):
        r"""Gets the volume_types of this InstanceTypeFlavorGroup.

        **参数解释**：该节点类型可选的磁盘类型列表，每种类型带有各可用区的售卖状态。 **约束限制**：不涉及。不同节点类型可选的磁盘类型可能不同，例如 clickhouse 的 zookeeper 节点仅支持部分磁盘类型。 **取值范围**：数组元素个数 0-32。 **默认取值**：不涉及，无可用磁盘类型时返回空数组。

        :return: The volume_types of this InstanceTypeFlavorGroup.
        :rtype: list[:class:`huaweicloudsdkcloudtable.v3.VolumeTypeDetail`]
        """
        return self._volume_types

    @volume_types.setter
    def volume_types(self, volume_types):
        r"""Sets the volume_types of this InstanceTypeFlavorGroup.

        **参数解释**：该节点类型可选的磁盘类型列表，每种类型带有各可用区的售卖状态。 **约束限制**：不涉及。不同节点类型可选的磁盘类型可能不同，例如 clickhouse 的 zookeeper 节点仅支持部分磁盘类型。 **取值范围**：数组元素个数 0-32。 **默认取值**：不涉及，无可用磁盘类型时返回空数组。

        :param volume_types: The volume_types of this InstanceTypeFlavorGroup.
        :type volume_types: list[:class:`huaweicloudsdkcloudtable.v3.VolumeTypeDetail`]
        """
        self._volume_types = volume_types

    @property
    def flavors(self):
        r"""Gets the flavors of this InstanceTypeFlavorGroup.

        **参数解释**：该节点类型下的规格列表。 **约束限制**：不涉及。 **取值范围**：数组元素个数 0-1024。 **默认取值**：不涉及。

        :return: The flavors of this InstanceTypeFlavorGroup.
        :rtype: list[:class:`huaweicloudsdkcloudtable.v3.FlavorDetail`]
        """
        return self._flavors

    @flavors.setter
    def flavors(self, flavors):
        r"""Sets the flavors of this InstanceTypeFlavorGroup.

        **参数解释**：该节点类型下的规格列表。 **约束限制**：不涉及。 **取值范围**：数组元素个数 0-1024。 **默认取值**：不涉及。

        :param flavors: The flavors of this InstanceTypeFlavorGroup.
        :type flavors: list[:class:`huaweicloudsdkcloudtable.v3.FlavorDetail`]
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
        if not isinstance(other, InstanceTypeFlavorGroup):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
