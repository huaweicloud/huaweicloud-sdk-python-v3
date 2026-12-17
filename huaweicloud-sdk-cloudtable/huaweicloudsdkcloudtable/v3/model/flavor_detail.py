# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class FlavorDetail:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'flavor': 'str',
        'cpu': 'int',
        'memory_gb': 'int',
        'flavor_disk_type': 'str',
        'volume_size_range': 'str',
        'az_status': 'list[dict(str, str)]'
    }

    attribute_map = {
        'flavor': 'flavor',
        'cpu': 'cpu',
        'memory_gb': 'memory_gb',
        'flavor_disk_type': 'flavor_disk_type',
        'volume_size_range': 'volume_size_range',
        'az_status': 'az_status'
    }

    def __init__(self, flavor=None, cpu=None, memory_gb=None, flavor_disk_type=None, volume_size_range=None, az_status=None):
        r"""FlavorDetail

        The model defined in huaweicloud sdk

        :param flavor: **参数解释**：节点规格，与创建集群请求中 cluster_instance_info.flavor 取值一致，可直接展示，例如 8U32G 表示 8 核 32 GB。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符，只允许字母与数字。 **默认取值**：不涉及。
        :type flavor: str
        :param cpu: **参数解释**：vCPU 核数，用于按规格大小排序或筛选。 **约束限制**：不涉及。 **取值范围**：1-1024。 **默认取值**：不涉及。
        :type cpu: int
        :param memory_gb: **参数解释**：内存大小，单位 GB，与 cpu 共同构成 flavor。 **约束限制**：不涉及。 **取值范围**：1-8192。 **默认取值**：不涉及。
        :type memory_gb: int
        :param flavor_disk_type: **参数解释**：存储类型，对应页面上的存储类型选项，与创建集群请求中 feature_map.flavor_disk_type 取值一致。 **约束限制**：不涉及。 **取值范围**：evs_type（云存储）。 **默认取值**：不涉及。
        :type flavor_disk_type: str
        :param volume_size_range: **参数解释**：单节点磁盘容量的可选范围，单位 GB，与创建集群请求中 cluster_instance_info.volume_size 对应。 **约束限制**：不涉及。规格在该区间内自由取值。 **取值范围**：形如 40-32000 的区间字符串。 **默认取值**：不涉及。
        :type volume_size_range: str
        :param az_status: **参数解释**：该规格在本区域各可用区的售卖状态，每个元素是以可用区编码为键、售卖状态为值的对象。 **约束限制**：不涉及。数组覆盖本区域全部可用区，未返回该规格的可用区状态为 sellout。 **取值范围**：数组元素个数 1-64；值取 normal（可售）、sellout（当前不可售）。 **默认取值**：不涉及。
        :type az_status: list[dict(str, str)]
        """
        
        

        self._flavor = None
        self._cpu = None
        self._memory_gb = None
        self._flavor_disk_type = None
        self._volume_size_range = None
        self._az_status = None
        self.discriminator = None

        self.flavor = flavor
        self.cpu = cpu
        self.memory_gb = memory_gb
        self.flavor_disk_type = flavor_disk_type
        self.volume_size_range = volume_size_range
        self.az_status = az_status

    @property
    def flavor(self):
        r"""Gets the flavor of this FlavorDetail.

        **参数解释**：节点规格，与创建集群请求中 cluster_instance_info.flavor 取值一致，可直接展示，例如 8U32G 表示 8 核 32 GB。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符，只允许字母与数字。 **默认取值**：不涉及。

        :return: The flavor of this FlavorDetail.
        :rtype: str
        """
        return self._flavor

    @flavor.setter
    def flavor(self, flavor):
        r"""Sets the flavor of this FlavorDetail.

        **参数解释**：节点规格，与创建集群请求中 cluster_instance_info.flavor 取值一致，可直接展示，例如 8U32G 表示 8 核 32 GB。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符，只允许字母与数字。 **默认取值**：不涉及。

        :param flavor: The flavor of this FlavorDetail.
        :type flavor: str
        """
        self._flavor = flavor

    @property
    def cpu(self):
        r"""Gets the cpu of this FlavorDetail.

        **参数解释**：vCPU 核数，用于按规格大小排序或筛选。 **约束限制**：不涉及。 **取值范围**：1-1024。 **默认取值**：不涉及。

        :return: The cpu of this FlavorDetail.
        :rtype: int
        """
        return self._cpu

    @cpu.setter
    def cpu(self, cpu):
        r"""Sets the cpu of this FlavorDetail.

        **参数解释**：vCPU 核数，用于按规格大小排序或筛选。 **约束限制**：不涉及。 **取值范围**：1-1024。 **默认取值**：不涉及。

        :param cpu: The cpu of this FlavorDetail.
        :type cpu: int
        """
        self._cpu = cpu

    @property
    def memory_gb(self):
        r"""Gets the memory_gb of this FlavorDetail.

        **参数解释**：内存大小，单位 GB，与 cpu 共同构成 flavor。 **约束限制**：不涉及。 **取值范围**：1-8192。 **默认取值**：不涉及。

        :return: The memory_gb of this FlavorDetail.
        :rtype: int
        """
        return self._memory_gb

    @memory_gb.setter
    def memory_gb(self, memory_gb):
        r"""Sets the memory_gb of this FlavorDetail.

        **参数解释**：内存大小，单位 GB，与 cpu 共同构成 flavor。 **约束限制**：不涉及。 **取值范围**：1-8192。 **默认取值**：不涉及。

        :param memory_gb: The memory_gb of this FlavorDetail.
        :type memory_gb: int
        """
        self._memory_gb = memory_gb

    @property
    def flavor_disk_type(self):
        r"""Gets the flavor_disk_type of this FlavorDetail.

        **参数解释**：存储类型，对应页面上的存储类型选项，与创建集群请求中 feature_map.flavor_disk_type 取值一致。 **约束限制**：不涉及。 **取值范围**：evs_type（云存储）。 **默认取值**：不涉及。

        :return: The flavor_disk_type of this FlavorDetail.
        :rtype: str
        """
        return self._flavor_disk_type

    @flavor_disk_type.setter
    def flavor_disk_type(self, flavor_disk_type):
        r"""Sets the flavor_disk_type of this FlavorDetail.

        **参数解释**：存储类型，对应页面上的存储类型选项，与创建集群请求中 feature_map.flavor_disk_type 取值一致。 **约束限制**：不涉及。 **取值范围**：evs_type（云存储）。 **默认取值**：不涉及。

        :param flavor_disk_type: The flavor_disk_type of this FlavorDetail.
        :type flavor_disk_type: str
        """
        self._flavor_disk_type = flavor_disk_type

    @property
    def volume_size_range(self):
        r"""Gets the volume_size_range of this FlavorDetail.

        **参数解释**：单节点磁盘容量的可选范围，单位 GB，与创建集群请求中 cluster_instance_info.volume_size 对应。 **约束限制**：不涉及。规格在该区间内自由取值。 **取值范围**：形如 40-32000 的区间字符串。 **默认取值**：不涉及。

        :return: The volume_size_range of this FlavorDetail.
        :rtype: str
        """
        return self._volume_size_range

    @volume_size_range.setter
    def volume_size_range(self, volume_size_range):
        r"""Sets the volume_size_range of this FlavorDetail.

        **参数解释**：单节点磁盘容量的可选范围，单位 GB，与创建集群请求中 cluster_instance_info.volume_size 对应。 **约束限制**：不涉及。规格在该区间内自由取值。 **取值范围**：形如 40-32000 的区间字符串。 **默认取值**：不涉及。

        :param volume_size_range: The volume_size_range of this FlavorDetail.
        :type volume_size_range: str
        """
        self._volume_size_range = volume_size_range

    @property
    def az_status(self):
        r"""Gets the az_status of this FlavorDetail.

        **参数解释**：该规格在本区域各可用区的售卖状态，每个元素是以可用区编码为键、售卖状态为值的对象。 **约束限制**：不涉及。数组覆盖本区域全部可用区，未返回该规格的可用区状态为 sellout。 **取值范围**：数组元素个数 1-64；值取 normal（可售）、sellout（当前不可售）。 **默认取值**：不涉及。

        :return: The az_status of this FlavorDetail.
        :rtype: list[dict(str, str)]
        """
        return self._az_status

    @az_status.setter
    def az_status(self, az_status):
        r"""Sets the az_status of this FlavorDetail.

        **参数解释**：该规格在本区域各可用区的售卖状态，每个元素是以可用区编码为键、售卖状态为值的对象。 **约束限制**：不涉及。数组覆盖本区域全部可用区，未返回该规格的可用区状态为 sellout。 **取值范围**：数组元素个数 1-64；值取 normal（可售）、sellout（当前不可售）。 **默认取值**：不涉及。

        :param az_status: The az_status of this FlavorDetail.
        :type az_status: list[dict(str, str)]
        """
        self._az_status = az_status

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
        if not isinstance(other, FlavorDetail):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
