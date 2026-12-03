# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class NodeTypeNpuInfo:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'name': 'str',
        'count': 'int',
        'cluster_network_info': 'ClusterNetworkInfo',
        'memory_info': 'MemoryInfo',
        'peak_compute': 'list[PeakCompute]',
        'bandwidth_gbs': 'int'
    }

    attribute_map = {
        'name': 'name',
        'count': 'count',
        'cluster_network_info': 'cluster_network_info',
        'memory_info': 'memory_info',
        'peak_compute': 'peak_compute',
        'bandwidth_gbs': 'bandwidth_gbs'
    }

    def __init__(self, name=None, count=None, cluster_network_info=None, memory_info=None, peak_compute=None, bandwidth_gbs=None):
        r"""NodeTypeNpuInfo

        The model defined in huaweicloud sdk

        :param name: **参数解释**: NPU设备型号，用于标识NPU的具体产品型号，决定NPU的计算能力和特性。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 
        :type name: str
        :param count: **参数解释**: 节点规格中NPU设备数量。该参数用于描述NPU算力规模。 **取值范围**: 最小1，最大64。 
        :type count: int
        :param cluster_network_info: 
        :type cluster_network_info: :class:`huaweicloudsdkaics.v2.ClusterNetworkInfo`
        :param memory_info: 
        :type memory_info: :class:`huaweicloudsdkaics.v2.MemoryInfo`
        :param peak_compute: **参数解释**: NPU设备的峰值算力信息列表，每个元素包含一种精度类型及其对应的算力值和单位。该参数用于描述NPU在不同精度下的峰值计算性能。 **取值范围**: 列表长度1-16。 
        :type peak_compute: list[:class:`huaweicloudsdkaics.v2.PeakCompute`]
        :param bandwidth_gbs: **参数解释**: NPU设备的显存带宽，单位为GB/s。该参数用于描述NPU显存的数据传输速率，影响大规模模型训练时的数据吞吐能力。 **取值范围**: 以实际设备为准，数值限制为1-99999999。 
        :type bandwidth_gbs: int
        """
        
        

        self._name = None
        self._count = None
        self._cluster_network_info = None
        self._memory_info = None
        self._peak_compute = None
        self._bandwidth_gbs = None
        self.discriminator = None

        self.name = name
        self.count = count
        self.cluster_network_info = cluster_network_info
        self.memory_info = memory_info
        self.peak_compute = peak_compute
        self.bandwidth_gbs = bandwidth_gbs

    @property
    def name(self):
        r"""Gets the name of this NodeTypeNpuInfo.

        **参数解释**: NPU设备型号，用于标识NPU的具体产品型号，决定NPU的计算能力和特性。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :return: The name of this NodeTypeNpuInfo.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this NodeTypeNpuInfo.

        **参数解释**: NPU设备型号，用于标识NPU的具体产品型号，决定NPU的计算能力和特性。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :param name: The name of this NodeTypeNpuInfo.
        :type name: str
        """
        self._name = name

    @property
    def count(self):
        r"""Gets the count of this NodeTypeNpuInfo.

        **参数解释**: 节点规格中NPU设备数量。该参数用于描述NPU算力规模。 **取值范围**: 最小1，最大64。 

        :return: The count of this NodeTypeNpuInfo.
        :rtype: int
        """
        return self._count

    @count.setter
    def count(self, count):
        r"""Sets the count of this NodeTypeNpuInfo.

        **参数解释**: 节点规格中NPU设备数量。该参数用于描述NPU算力规模。 **取值范围**: 最小1，最大64。 

        :param count: The count of this NodeTypeNpuInfo.
        :type count: int
        """
        self._count = count

    @property
    def cluster_network_info(self):
        r"""Gets the cluster_network_info of this NodeTypeNpuInfo.

        :return: The cluster_network_info of this NodeTypeNpuInfo.
        :rtype: :class:`huaweicloudsdkaics.v2.ClusterNetworkInfo`
        """
        return self._cluster_network_info

    @cluster_network_info.setter
    def cluster_network_info(self, cluster_network_info):
        r"""Sets the cluster_network_info of this NodeTypeNpuInfo.

        :param cluster_network_info: The cluster_network_info of this NodeTypeNpuInfo.
        :type cluster_network_info: :class:`huaweicloudsdkaics.v2.ClusterNetworkInfo`
        """
        self._cluster_network_info = cluster_network_info

    @property
    def memory_info(self):
        r"""Gets the memory_info of this NodeTypeNpuInfo.

        :return: The memory_info of this NodeTypeNpuInfo.
        :rtype: :class:`huaweicloudsdkaics.v2.MemoryInfo`
        """
        return self._memory_info

    @memory_info.setter
    def memory_info(self, memory_info):
        r"""Sets the memory_info of this NodeTypeNpuInfo.

        :param memory_info: The memory_info of this NodeTypeNpuInfo.
        :type memory_info: :class:`huaweicloudsdkaics.v2.MemoryInfo`
        """
        self._memory_info = memory_info

    @property
    def peak_compute(self):
        r"""Gets the peak_compute of this NodeTypeNpuInfo.

        **参数解释**: NPU设备的峰值算力信息列表，每个元素包含一种精度类型及其对应的算力值和单位。该参数用于描述NPU在不同精度下的峰值计算性能。 **取值范围**: 列表长度1-16。 

        :return: The peak_compute of this NodeTypeNpuInfo.
        :rtype: list[:class:`huaweicloudsdkaics.v2.PeakCompute`]
        """
        return self._peak_compute

    @peak_compute.setter
    def peak_compute(self, peak_compute):
        r"""Sets the peak_compute of this NodeTypeNpuInfo.

        **参数解释**: NPU设备的峰值算力信息列表，每个元素包含一种精度类型及其对应的算力值和单位。该参数用于描述NPU在不同精度下的峰值计算性能。 **取值范围**: 列表长度1-16。 

        :param peak_compute: The peak_compute of this NodeTypeNpuInfo.
        :type peak_compute: list[:class:`huaweicloudsdkaics.v2.PeakCompute`]
        """
        self._peak_compute = peak_compute

    @property
    def bandwidth_gbs(self):
        r"""Gets the bandwidth_gbs of this NodeTypeNpuInfo.

        **参数解释**: NPU设备的显存带宽，单位为GB/s。该参数用于描述NPU显存的数据传输速率，影响大规模模型训练时的数据吞吐能力。 **取值范围**: 以实际设备为准，数值限制为1-99999999。 

        :return: The bandwidth_gbs of this NodeTypeNpuInfo.
        :rtype: int
        """
        return self._bandwidth_gbs

    @bandwidth_gbs.setter
    def bandwidth_gbs(self, bandwidth_gbs):
        r"""Sets the bandwidth_gbs of this NodeTypeNpuInfo.

        **参数解释**: NPU设备的显存带宽，单位为GB/s。该参数用于描述NPU显存的数据传输速率，影响大规模模型训练时的数据吞吐能力。 **取值范围**: 以实际设备为准，数值限制为1-99999999。 

        :param bandwidth_gbs: The bandwidth_gbs of this NodeTypeNpuInfo.
        :type bandwidth_gbs: int
        """
        self._bandwidth_gbs = bandwidth_gbs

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
        if not isinstance(other, NodeTypeNpuInfo):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
