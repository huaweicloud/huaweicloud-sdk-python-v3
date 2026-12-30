# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListTrafficMirrorFiltersRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'id': 'list[str]',
        'name': 'list[str]',
        'description': 'list[str]',
        'limit': 'int',
        'marker': 'str',
        'type': 'list[str]'
    }

    attribute_map = {
        'id': 'id',
        'name': 'name',
        'description': 'description',
        'limit': 'limit',
        'marker': 'marker',
        'type': 'type'
    }

    def __init__(self, id=None, name=None, description=None, limit=None, marker=None, type=None):
        r"""ListTrafficMirrorFiltersRequest

        The model defined in huaweicloud sdk

        :param id: 使用ID过滤查询或排序
        :type id: list[str]
        :param name: 使用name过滤或排序
        :type name: list[str]
        :param description: 使用description过滤查询
        :type description: list[str]
        :param limit: 功能说明：每页返回的个数 取值范围：0-2000
        :type limit: int
        :param marker: 分页查询起始的资源ID，为空时查询第一页
        :type marker: str
        :param type: **参数解释**： 流量镜像筛选条件的镜像源类型，可以通过此字段过滤流量镜像筛选条件，支持传入多个类型过滤。 **约束限制**： 不涉及。 **取值范围**： - eni：弹性网卡  **默认取值**： 不涉及。
        :type type: list[str]
        """
        
        

        self._id = None
        self._name = None
        self._description = None
        self._limit = None
        self._marker = None
        self._type = None
        self.discriminator = None

        if id is not None:
            self.id = id
        if name is not None:
            self.name = name
        if description is not None:
            self.description = description
        if limit is not None:
            self.limit = limit
        if marker is not None:
            self.marker = marker
        if type is not None:
            self.type = type

    @property
    def id(self):
        r"""Gets the id of this ListTrafficMirrorFiltersRequest.

        使用ID过滤查询或排序

        :return: The id of this ListTrafficMirrorFiltersRequest.
        :rtype: list[str]
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this ListTrafficMirrorFiltersRequest.

        使用ID过滤查询或排序

        :param id: The id of this ListTrafficMirrorFiltersRequest.
        :type id: list[str]
        """
        self._id = id

    @property
    def name(self):
        r"""Gets the name of this ListTrafficMirrorFiltersRequest.

        使用name过滤或排序

        :return: The name of this ListTrafficMirrorFiltersRequest.
        :rtype: list[str]
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this ListTrafficMirrorFiltersRequest.

        使用name过滤或排序

        :param name: The name of this ListTrafficMirrorFiltersRequest.
        :type name: list[str]
        """
        self._name = name

    @property
    def description(self):
        r"""Gets the description of this ListTrafficMirrorFiltersRequest.

        使用description过滤查询

        :return: The description of this ListTrafficMirrorFiltersRequest.
        :rtype: list[str]
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this ListTrafficMirrorFiltersRequest.

        使用description过滤查询

        :param description: The description of this ListTrafficMirrorFiltersRequest.
        :type description: list[str]
        """
        self._description = description

    @property
    def limit(self):
        r"""Gets the limit of this ListTrafficMirrorFiltersRequest.

        功能说明：每页返回的个数 取值范围：0-2000

        :return: The limit of this ListTrafficMirrorFiltersRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ListTrafficMirrorFiltersRequest.

        功能说明：每页返回的个数 取值范围：0-2000

        :param limit: The limit of this ListTrafficMirrorFiltersRequest.
        :type limit: int
        """
        self._limit = limit

    @property
    def marker(self):
        r"""Gets the marker of this ListTrafficMirrorFiltersRequest.

        分页查询起始的资源ID，为空时查询第一页

        :return: The marker of this ListTrafficMirrorFiltersRequest.
        :rtype: str
        """
        return self._marker

    @marker.setter
    def marker(self, marker):
        r"""Sets the marker of this ListTrafficMirrorFiltersRequest.

        分页查询起始的资源ID，为空时查询第一页

        :param marker: The marker of this ListTrafficMirrorFiltersRequest.
        :type marker: str
        """
        self._marker = marker

    @property
    def type(self):
        r"""Gets the type of this ListTrafficMirrorFiltersRequest.

        **参数解释**： 流量镜像筛选条件的镜像源类型，可以通过此字段过滤流量镜像筛选条件，支持传入多个类型过滤。 **约束限制**： 不涉及。 **取值范围**： - eni：弹性网卡  **默认取值**： 不涉及。

        :return: The type of this ListTrafficMirrorFiltersRequest.
        :rtype: list[str]
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this ListTrafficMirrorFiltersRequest.

        **参数解释**： 流量镜像筛选条件的镜像源类型，可以通过此字段过滤流量镜像筛选条件，支持传入多个类型过滤。 **约束限制**： 不涉及。 **取值范围**： - eni：弹性网卡  **默认取值**： 不涉及。

        :param type: The type of this ListTrafficMirrorFiltersRequest.
        :type type: list[str]
        """
        self._type = type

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
        if not isinstance(other, ListTrafficMirrorFiltersRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
