# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class NodeInfo:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'count': 'int',
        'cpu_info': 'CpuInfo',
        'memory_info': 'MemoryInfo',
        'local_disk_infos': 'list[LocalDiskInfo]'
    }

    attribute_map = {
        'count': 'count',
        'cpu_info': 'cpu_info',
        'memory_info': 'memory_info',
        'local_disk_infos': 'local_disk_infos'
    }

    def __init__(self, count=None, cpu_info=None, memory_info=None, local_disk_infos=None):
        r"""NodeInfo

        The model defined in huaweicloud sdk

        :param count: **参数解释**: 超节点中包含的计算节点总数。该参数用于描述超节点的计算规模，决定超节点可提供的计算能力。 **取值范围**: 以实际物理设备为准。数值范围是1到100000。 
        :type count: int
        :param cpu_info: 
        :type cpu_info: :class:`huaweicloudsdkaics.v2.CpuInfo`
        :param memory_info: 
        :type memory_info: :class:`huaweicloudsdkaics.v2.MemoryInfo`
        :param local_disk_infos: **参数解释**: 计算节点的本地磁盘规格信息列表，包含本地盘类型、数量和容量等配置。 **取值范围**: 列表长度1-30。 
        :type local_disk_infos: list[:class:`huaweicloudsdkaics.v2.LocalDiskInfo`]
        """
        
        

        self._count = None
        self._cpu_info = None
        self._memory_info = None
        self._local_disk_infos = None
        self.discriminator = None

        self.count = count
        self.cpu_info = cpu_info
        self.memory_info = memory_info
        if local_disk_infos is not None:
            self.local_disk_infos = local_disk_infos

    @property
    def count(self):
        r"""Gets the count of this NodeInfo.

        **参数解释**: 超节点中包含的计算节点总数。该参数用于描述超节点的计算规模，决定超节点可提供的计算能力。 **取值范围**: 以实际物理设备为准。数值范围是1到100000。 

        :return: The count of this NodeInfo.
        :rtype: int
        """
        return self._count

    @count.setter
    def count(self, count):
        r"""Sets the count of this NodeInfo.

        **参数解释**: 超节点中包含的计算节点总数。该参数用于描述超节点的计算规模，决定超节点可提供的计算能力。 **取值范围**: 以实际物理设备为准。数值范围是1到100000。 

        :param count: The count of this NodeInfo.
        :type count: int
        """
        self._count = count

    @property
    def cpu_info(self):
        r"""Gets the cpu_info of this NodeInfo.

        :return: The cpu_info of this NodeInfo.
        :rtype: :class:`huaweicloudsdkaics.v2.CpuInfo`
        """
        return self._cpu_info

    @cpu_info.setter
    def cpu_info(self, cpu_info):
        r"""Sets the cpu_info of this NodeInfo.

        :param cpu_info: The cpu_info of this NodeInfo.
        :type cpu_info: :class:`huaweicloudsdkaics.v2.CpuInfo`
        """
        self._cpu_info = cpu_info

    @property
    def memory_info(self):
        r"""Gets the memory_info of this NodeInfo.

        :return: The memory_info of this NodeInfo.
        :rtype: :class:`huaweicloudsdkaics.v2.MemoryInfo`
        """
        return self._memory_info

    @memory_info.setter
    def memory_info(self, memory_info):
        r"""Sets the memory_info of this NodeInfo.

        :param memory_info: The memory_info of this NodeInfo.
        :type memory_info: :class:`huaweicloudsdkaics.v2.MemoryInfo`
        """
        self._memory_info = memory_info

    @property
    def local_disk_infos(self):
        r"""Gets the local_disk_infos of this NodeInfo.

        **参数解释**: 计算节点的本地磁盘规格信息列表，包含本地盘类型、数量和容量等配置。 **取值范围**: 列表长度1-30。 

        :return: The local_disk_infos of this NodeInfo.
        :rtype: list[:class:`huaweicloudsdkaics.v2.LocalDiskInfo`]
        """
        return self._local_disk_infos

    @local_disk_infos.setter
    def local_disk_infos(self, local_disk_infos):
        r"""Sets the local_disk_infos of this NodeInfo.

        **参数解释**: 计算节点的本地磁盘规格信息列表，包含本地盘类型、数量和容量等配置。 **取值范围**: 列表长度1-30。 

        :param local_disk_infos: The local_disk_infos of this NodeInfo.
        :type local_disk_infos: list[:class:`huaweicloudsdkaics.v2.LocalDiskInfo`]
        """
        self._local_disk_infos = local_disk_infos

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
        if not isinstance(other, NodeInfo):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
