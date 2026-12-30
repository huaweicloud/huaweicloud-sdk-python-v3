# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListClustersRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'x_language': 'str',
        'offset': 'int',
        'limit': 'int',
        'enterprise_project_id': 'str',
        'cluster_id': 'str',
        'cluster_name': 'str'
    }

    attribute_map = {
        'x_language': 'X-Language',
        'offset': 'offset',
        'limit': 'limit',
        'enterprise_project_id': 'enterprise_project_id',
        'cluster_id': 'cluster_id',
        'cluster_name': 'cluster_name'
    }

    def __init__(self, x_language=None, offset=None, limit=None, enterprise_project_id=None, cluster_id=None, cluster_name=None):
        r"""ListClustersRequest

        The model defined in huaweicloud sdk

        :param x_language: **参数解释**：语言类型。 **约束限制**：不涉及 **取值范围**： - zh-cn：中文 - en-us：英文  **默认取值**：en-us。
        :type x_language: str
        :param offset: **参数解释**：分页偏移量，从0开始。 **约束限制**：不涉及 **取值范围**：大于等于0。 **默认取值**：0。
        :type offset: int
        :param limit: **参数解释**：每页返回的数据条数，用于分页控制。 **约束限制**：不涉及 **取值范围**：1到100之间（含1和100）的整数。 **默认取值**：10。
        :type limit: int
        :param enterprise_project_id: **参数解释**：企业项目ID。 **约束限制**：不涉及 **取值范围**：只能由英文字母和数字组成，且长度为1-64个字符，传all表示查询全部企业项目下的集群。 **默认取值**：不涉及
        :type enterprise_project_id: str
        :param cluster_id: **参数解释**：按集群ID精确过滤。 **约束限制**：不涉及 **取值范围**：只能由英文字母、数字以及“-”组成，且长度为1-64个字符。 **默认取值**：不涉及
        :type cluster_id: str
        :param cluster_name: **参数解释**：按集群名称过滤。 **约束限制**：不涉及 **取值范围**：只能由英文字母、数字及“-”组成，以英文字母开头，且长度为4-64个字符。 **默认取值**：不涉及
        :type cluster_name: str
        """
        
        

        self._x_language = None
        self._offset = None
        self._limit = None
        self._enterprise_project_id = None
        self._cluster_id = None
        self._cluster_name = None
        self.discriminator = None

        if x_language is not None:
            self.x_language = x_language
        if offset is not None:
            self.offset = offset
        if limit is not None:
            self.limit = limit
        if enterprise_project_id is not None:
            self.enterprise_project_id = enterprise_project_id
        if cluster_id is not None:
            self.cluster_id = cluster_id
        if cluster_name is not None:
            self.cluster_name = cluster_name

    @property
    def x_language(self):
        r"""Gets the x_language of this ListClustersRequest.

        **参数解释**：语言类型。 **约束限制**：不涉及 **取值范围**： - zh-cn：中文 - en-us：英文  **默认取值**：en-us。

        :return: The x_language of this ListClustersRequest.
        :rtype: str
        """
        return self._x_language

    @x_language.setter
    def x_language(self, x_language):
        r"""Sets the x_language of this ListClustersRequest.

        **参数解释**：语言类型。 **约束限制**：不涉及 **取值范围**： - zh-cn：中文 - en-us：英文  **默认取值**：en-us。

        :param x_language: The x_language of this ListClustersRequest.
        :type x_language: str
        """
        self._x_language = x_language

    @property
    def offset(self):
        r"""Gets the offset of this ListClustersRequest.

        **参数解释**：分页偏移量，从0开始。 **约束限制**：不涉及 **取值范围**：大于等于0。 **默认取值**：0。

        :return: The offset of this ListClustersRequest.
        :rtype: int
        """
        return self._offset

    @offset.setter
    def offset(self, offset):
        r"""Sets the offset of this ListClustersRequest.

        **参数解释**：分页偏移量，从0开始。 **约束限制**：不涉及 **取值范围**：大于等于0。 **默认取值**：0。

        :param offset: The offset of this ListClustersRequest.
        :type offset: int
        """
        self._offset = offset

    @property
    def limit(self):
        r"""Gets the limit of this ListClustersRequest.

        **参数解释**：每页返回的数据条数，用于分页控制。 **约束限制**：不涉及 **取值范围**：1到100之间（含1和100）的整数。 **默认取值**：10。

        :return: The limit of this ListClustersRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ListClustersRequest.

        **参数解释**：每页返回的数据条数，用于分页控制。 **约束限制**：不涉及 **取值范围**：1到100之间（含1和100）的整数。 **默认取值**：10。

        :param limit: The limit of this ListClustersRequest.
        :type limit: int
        """
        self._limit = limit

    @property
    def enterprise_project_id(self):
        r"""Gets the enterprise_project_id of this ListClustersRequest.

        **参数解释**：企业项目ID。 **约束限制**：不涉及 **取值范围**：只能由英文字母和数字组成，且长度为1-64个字符，传all表示查询全部企业项目下的集群。 **默认取值**：不涉及

        :return: The enterprise_project_id of this ListClustersRequest.
        :rtype: str
        """
        return self._enterprise_project_id

    @enterprise_project_id.setter
    def enterprise_project_id(self, enterprise_project_id):
        r"""Sets the enterprise_project_id of this ListClustersRequest.

        **参数解释**：企业项目ID。 **约束限制**：不涉及 **取值范围**：只能由英文字母和数字组成，且长度为1-64个字符，传all表示查询全部企业项目下的集群。 **默认取值**：不涉及

        :param enterprise_project_id: The enterprise_project_id of this ListClustersRequest.
        :type enterprise_project_id: str
        """
        self._enterprise_project_id = enterprise_project_id

    @property
    def cluster_id(self):
        r"""Gets the cluster_id of this ListClustersRequest.

        **参数解释**：按集群ID精确过滤。 **约束限制**：不涉及 **取值范围**：只能由英文字母、数字以及“-”组成，且长度为1-64个字符。 **默认取值**：不涉及

        :return: The cluster_id of this ListClustersRequest.
        :rtype: str
        """
        return self._cluster_id

    @cluster_id.setter
    def cluster_id(self, cluster_id):
        r"""Sets the cluster_id of this ListClustersRequest.

        **参数解释**：按集群ID精确过滤。 **约束限制**：不涉及 **取值范围**：只能由英文字母、数字以及“-”组成，且长度为1-64个字符。 **默认取值**：不涉及

        :param cluster_id: The cluster_id of this ListClustersRequest.
        :type cluster_id: str
        """
        self._cluster_id = cluster_id

    @property
    def cluster_name(self):
        r"""Gets the cluster_name of this ListClustersRequest.

        **参数解释**：按集群名称过滤。 **约束限制**：不涉及 **取值范围**：只能由英文字母、数字及“-”组成，以英文字母开头，且长度为4-64个字符。 **默认取值**：不涉及

        :return: The cluster_name of this ListClustersRequest.
        :rtype: str
        """
        return self._cluster_name

    @cluster_name.setter
    def cluster_name(self, cluster_name):
        r"""Sets the cluster_name of this ListClustersRequest.

        **参数解释**：按集群名称过滤。 **约束限制**：不涉及 **取值范围**：只能由英文字母、数字及“-”组成，以英文字母开头，且长度为4-64个字符。 **默认取值**：不涉及

        :param cluster_name: The cluster_name of this ListClustersRequest.
        :type cluster_name: str
        """
        self._cluster_name = cluster_name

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
        if not isinstance(other, ListClustersRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
