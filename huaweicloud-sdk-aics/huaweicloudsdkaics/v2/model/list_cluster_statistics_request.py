# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListClusterStatisticsRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'cluster_ids': 'list[str]',
        'limit': 'int',
        'marker': 'str'
    }

    attribute_map = {
        'cluster_ids': 'cluster_ids',
        'limit': 'limit',
        'marker': 'marker'
    }

    def __init__(self, cluster_ids=None, limit=None, marker=None):
        r"""ListClusterStatisticsRequest

        The model defined in huaweicloud sdk

        :param cluster_ids: **参数解释**: 集群ID列表，用于批量查询指定集群的资源统计信息。可从查询集群列表接口获取。 **约束限制**: 最多20个ID，多个ID以逗号分隔。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 
        :type cluster_ids: list[str]
        :param limit: **参数解释**: 集群资源分页查询单页记录数量。 **约束限制**: 不涉及。 **取值范围**: 1~20。 **默认取值**: 10。 
        :type limit: int
        :param marker: **参数解释**: 分页标记，本次请求获取该标记后的资源，base64编码。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 
        :type marker: str
        """
        
        

        self._cluster_ids = None
        self._limit = None
        self._marker = None
        self.discriminator = None

        if cluster_ids is not None:
            self.cluster_ids = cluster_ids
        if limit is not None:
            self.limit = limit
        if marker is not None:
            self.marker = marker

    @property
    def cluster_ids(self):
        r"""Gets the cluster_ids of this ListClusterStatisticsRequest.

        **参数解释**: 集群ID列表，用于批量查询指定集群的资源统计信息。可从查询集群列表接口获取。 **约束限制**: 最多20个ID，多个ID以逗号分隔。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :return: The cluster_ids of this ListClusterStatisticsRequest.
        :rtype: list[str]
        """
        return self._cluster_ids

    @cluster_ids.setter
    def cluster_ids(self, cluster_ids):
        r"""Sets the cluster_ids of this ListClusterStatisticsRequest.

        **参数解释**: 集群ID列表，用于批量查询指定集群的资源统计信息。可从查询集群列表接口获取。 **约束限制**: 最多20个ID，多个ID以逗号分隔。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :param cluster_ids: The cluster_ids of this ListClusterStatisticsRequest.
        :type cluster_ids: list[str]
        """
        self._cluster_ids = cluster_ids

    @property
    def limit(self):
        r"""Gets the limit of this ListClusterStatisticsRequest.

        **参数解释**: 集群资源分页查询单页记录数量。 **约束限制**: 不涉及。 **取值范围**: 1~20。 **默认取值**: 10。 

        :return: The limit of this ListClusterStatisticsRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ListClusterStatisticsRequest.

        **参数解释**: 集群资源分页查询单页记录数量。 **约束限制**: 不涉及。 **取值范围**: 1~20。 **默认取值**: 10。 

        :param limit: The limit of this ListClusterStatisticsRequest.
        :type limit: int
        """
        self._limit = limit

    @property
    def marker(self):
        r"""Gets the marker of this ListClusterStatisticsRequest.

        **参数解释**: 分页标记，本次请求获取该标记后的资源，base64编码。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :return: The marker of this ListClusterStatisticsRequest.
        :rtype: str
        """
        return self._marker

    @marker.setter
    def marker(self, marker):
        r"""Sets the marker of this ListClusterStatisticsRequest.

        **参数解释**: 分页标记，本次请求获取该标记后的资源，base64编码。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :param marker: The marker of this ListClusterStatisticsRequest.
        :type marker: str
        """
        self._marker = marker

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
        if not isinstance(other, ListClusterStatisticsRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
