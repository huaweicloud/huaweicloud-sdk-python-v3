# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListNodeHealthRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'cluster_id': 'str',
        'limit': 'int',
        'marker': 'str',
        'node_category': 'str',
        'hypernode_id': 'str'
    }

    attribute_map = {
        'cluster_id': 'cluster_id',
        'limit': 'limit',
        'marker': 'marker',
        'node_category': 'node_category',
        'hypernode_id': 'hypernode_id'
    }

    def __init__(self, cluster_id=None, limit=None, marker=None, node_category=None, hypernode_id=None):
        r"""ListNodeHealthRequest

        The model defined in huaweicloud sdk

        :param cluster_id: **参数解释**: 集群唯一标识UUID。查询指定集群下节点的健康状态。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 
        :type cluster_id: str
        :param limit: **参数解释**: 分页查询单页记录数量。 **约束限制**: 不涉及。 **取值范围**: 1~100。 **默认取值**: 20。 
        :type limit: int
        :param marker: **参数解释**: 分页标记，本次请求获取该标记后的资源，base64编码。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 
        :type marker: str
        :param node_category: **参数解释**: 节点类别。 **约束限制**: 不涉及。 **取值范围**:  - NODE：单节点（非超节点下节点）。 - HYPERNODE_NODE：超节点下的节点。  **默认取值**: 不传则查询所有类别。 
        :type node_category: str
        :param hypernode_id: **参数解释**: 超节点唯一标识UUID。查询指定超节点下节点的健康状态。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 
        :type hypernode_id: str
        """
        
        

        self._cluster_id = None
        self._limit = None
        self._marker = None
        self._node_category = None
        self._hypernode_id = None
        self.discriminator = None

        self.cluster_id = cluster_id
        if limit is not None:
            self.limit = limit
        if marker is not None:
            self.marker = marker
        if node_category is not None:
            self.node_category = node_category
        if hypernode_id is not None:
            self.hypernode_id = hypernode_id

    @property
    def cluster_id(self):
        r"""Gets the cluster_id of this ListNodeHealthRequest.

        **参数解释**: 集群唯一标识UUID。查询指定集群下节点的健康状态。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :return: The cluster_id of this ListNodeHealthRequest.
        :rtype: str
        """
        return self._cluster_id

    @cluster_id.setter
    def cluster_id(self, cluster_id):
        r"""Sets the cluster_id of this ListNodeHealthRequest.

        **参数解释**: 集群唯一标识UUID。查询指定集群下节点的健康状态。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :param cluster_id: The cluster_id of this ListNodeHealthRequest.
        :type cluster_id: str
        """
        self._cluster_id = cluster_id

    @property
    def limit(self):
        r"""Gets the limit of this ListNodeHealthRequest.

        **参数解释**: 分页查询单页记录数量。 **约束限制**: 不涉及。 **取值范围**: 1~100。 **默认取值**: 20。 

        :return: The limit of this ListNodeHealthRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ListNodeHealthRequest.

        **参数解释**: 分页查询单页记录数量。 **约束限制**: 不涉及。 **取值范围**: 1~100。 **默认取值**: 20。 

        :param limit: The limit of this ListNodeHealthRequest.
        :type limit: int
        """
        self._limit = limit

    @property
    def marker(self):
        r"""Gets the marker of this ListNodeHealthRequest.

        **参数解释**: 分页标记，本次请求获取该标记后的资源，base64编码。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :return: The marker of this ListNodeHealthRequest.
        :rtype: str
        """
        return self._marker

    @marker.setter
    def marker(self, marker):
        r"""Sets the marker of this ListNodeHealthRequest.

        **参数解释**: 分页标记，本次请求获取该标记后的资源，base64编码。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :param marker: The marker of this ListNodeHealthRequest.
        :type marker: str
        """
        self._marker = marker

    @property
    def node_category(self):
        r"""Gets the node_category of this ListNodeHealthRequest.

        **参数解释**: 节点类别。 **约束限制**: 不涉及。 **取值范围**:  - NODE：单节点（非超节点下节点）。 - HYPERNODE_NODE：超节点下的节点。  **默认取值**: 不传则查询所有类别。 

        :return: The node_category of this ListNodeHealthRequest.
        :rtype: str
        """
        return self._node_category

    @node_category.setter
    def node_category(self, node_category):
        r"""Sets the node_category of this ListNodeHealthRequest.

        **参数解释**: 节点类别。 **约束限制**: 不涉及。 **取值范围**:  - NODE：单节点（非超节点下节点）。 - HYPERNODE_NODE：超节点下的节点。  **默认取值**: 不传则查询所有类别。 

        :param node_category: The node_category of this ListNodeHealthRequest.
        :type node_category: str
        """
        self._node_category = node_category

    @property
    def hypernode_id(self):
        r"""Gets the hypernode_id of this ListNodeHealthRequest.

        **参数解释**: 超节点唯一标识UUID。查询指定超节点下节点的健康状态。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :return: The hypernode_id of this ListNodeHealthRequest.
        :rtype: str
        """
        return self._hypernode_id

    @hypernode_id.setter
    def hypernode_id(self, hypernode_id):
        r"""Sets the hypernode_id of this ListNodeHealthRequest.

        **参数解释**: 超节点唯一标识UUID。查询指定超节点下节点的健康状态。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :param hypernode_id: The hypernode_id of this ListNodeHealthRequest.
        :type hypernode_id: str
        """
        self._hypernode_id = hypernode_id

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
        if not isinstance(other, ListNodeHealthRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
