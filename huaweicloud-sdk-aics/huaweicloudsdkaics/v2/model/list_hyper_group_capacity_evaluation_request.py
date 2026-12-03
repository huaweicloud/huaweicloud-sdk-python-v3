# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListHyperGroupCapacityEvaluationRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'marker': 'str',
        'limit': 'int',
        'hypernode_types': 'list[str]',
        'hyper_group_id': 'str'
    }

    attribute_map = {
        'marker': 'marker',
        'limit': 'limit',
        'hypernode_types': 'hypernode_types',
        'hyper_group_id': 'hyper_group_id'
    }

    def __init__(self, marker=None, limit=None, hypernode_types=None, hyper_group_id=None):
        r"""ListHyperGroupCapacityEvaluationRequest

        The model defined in huaweicloud sdk

        :param marker: **参数解释**: 分页标记，本次请求获取该标记后的资源，base64编码。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 
        :type marker: str
        :param limit: **参数解释**: 分页查询单页记录数量。 **约束限制**: 不涉及。 **取值范围**: 1-10。 **默认取值**: 10。 
        :type limit: int
        :param hypernode_types: **参数解释**: 超节点规格列表，用于筛选指定规格的可售情况。可从查询超节点类型列表接口获取。 **约束限制**: 最多10个规格。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 **默认取值**: 不涉及。 
        :type hypernode_types: list[str]
        :param hyper_group_id: **参数解释**: 超节点组ID，用于筛选指定超节点组的可售情况。可从查询超节点组列表接口获取。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 
        :type hyper_group_id: str
        """
        
        

        self._marker = None
        self._limit = None
        self._hypernode_types = None
        self._hyper_group_id = None
        self.discriminator = None

        if marker is not None:
            self.marker = marker
        if limit is not None:
            self.limit = limit
        if hypernode_types is not None:
            self.hypernode_types = hypernode_types
        self.hyper_group_id = hyper_group_id

    @property
    def marker(self):
        r"""Gets the marker of this ListHyperGroupCapacityEvaluationRequest.

        **参数解释**: 分页标记，本次请求获取该标记后的资源，base64编码。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :return: The marker of this ListHyperGroupCapacityEvaluationRequest.
        :rtype: str
        """
        return self._marker

    @marker.setter
    def marker(self, marker):
        r"""Sets the marker of this ListHyperGroupCapacityEvaluationRequest.

        **参数解释**: 分页标记，本次请求获取该标记后的资源，base64编码。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :param marker: The marker of this ListHyperGroupCapacityEvaluationRequest.
        :type marker: str
        """
        self._marker = marker

    @property
    def limit(self):
        r"""Gets the limit of this ListHyperGroupCapacityEvaluationRequest.

        **参数解释**: 分页查询单页记录数量。 **约束限制**: 不涉及。 **取值范围**: 1-10。 **默认取值**: 10。 

        :return: The limit of this ListHyperGroupCapacityEvaluationRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ListHyperGroupCapacityEvaluationRequest.

        **参数解释**: 分页查询单页记录数量。 **约束限制**: 不涉及。 **取值范围**: 1-10。 **默认取值**: 10。 

        :param limit: The limit of this ListHyperGroupCapacityEvaluationRequest.
        :type limit: int
        """
        self._limit = limit

    @property
    def hypernode_types(self):
        r"""Gets the hypernode_types of this ListHyperGroupCapacityEvaluationRequest.

        **参数解释**: 超节点规格列表，用于筛选指定规格的可售情况。可从查询超节点类型列表接口获取。 **约束限制**: 最多10个规格。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值**: 不涉及。 

        :return: The hypernode_types of this ListHyperGroupCapacityEvaluationRequest.
        :rtype: list[str]
        """
        return self._hypernode_types

    @hypernode_types.setter
    def hypernode_types(self, hypernode_types):
        r"""Sets the hypernode_types of this ListHyperGroupCapacityEvaluationRequest.

        **参数解释**: 超节点规格列表，用于筛选指定规格的可售情况。可从查询超节点类型列表接口获取。 **约束限制**: 最多10个规格。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值**: 不涉及。 

        :param hypernode_types: The hypernode_types of this ListHyperGroupCapacityEvaluationRequest.
        :type hypernode_types: list[str]
        """
        self._hypernode_types = hypernode_types

    @property
    def hyper_group_id(self):
        r"""Gets the hyper_group_id of this ListHyperGroupCapacityEvaluationRequest.

        **参数解释**: 超节点组ID，用于筛选指定超节点组的可售情况。可从查询超节点组列表接口获取。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :return: The hyper_group_id of this ListHyperGroupCapacityEvaluationRequest.
        :rtype: str
        """
        return self._hyper_group_id

    @hyper_group_id.setter
    def hyper_group_id(self, hyper_group_id):
        r"""Sets the hyper_group_id of this ListHyperGroupCapacityEvaluationRequest.

        **参数解释**: 超节点组ID，用于筛选指定超节点组的可售情况。可从查询超节点组列表接口获取。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :param hyper_group_id: The hyper_group_id of this ListHyperGroupCapacityEvaluationRequest.
        :type hyper_group_id: str
        """
        self._hyper_group_id = hyper_group_id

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
        if not isinstance(other, ListHyperGroupCapacityEvaluationRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
