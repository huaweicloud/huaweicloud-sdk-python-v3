# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListFlavorsResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'datastores': 'list[DatastoreFlavors]',
        'x_request_id': 'str'
    }

    attribute_map = {
        'datastores': 'datastores',
        'x_request_id': 'X-Request-Id'
    }

    def __init__(self, datastores=None, x_request_id=None):
        r"""ListFlavorsResponse

        The model defined in huaweicloud sdk

        :param datastores: **参数解释**：按引擎与版本分组的规格信息。 **约束限制**：不涉及。datastore_type 与 datastore_version 都指定时只有一个元素。 **取值范围**：数组元素个数 0-64。 **默认取值**：不涉及，无匹配数据时返回空数组。
        :type datastores: list[:class:`huaweicloudsdkcloudtable.v3.DatastoreFlavors`]
        :param x_request_id: 
        :type x_request_id: str
        """
        
        super().__init__()

        self._datastores = None
        self._x_request_id = None
        self.discriminator = None

        if datastores is not None:
            self.datastores = datastores
        if x_request_id is not None:
            self.x_request_id = x_request_id

    @property
    def datastores(self):
        r"""Gets the datastores of this ListFlavorsResponse.

        **参数解释**：按引擎与版本分组的规格信息。 **约束限制**：不涉及。datastore_type 与 datastore_version 都指定时只有一个元素。 **取值范围**：数组元素个数 0-64。 **默认取值**：不涉及，无匹配数据时返回空数组。

        :return: The datastores of this ListFlavorsResponse.
        :rtype: list[:class:`huaweicloudsdkcloudtable.v3.DatastoreFlavors`]
        """
        return self._datastores

    @datastores.setter
    def datastores(self, datastores):
        r"""Sets the datastores of this ListFlavorsResponse.

        **参数解释**：按引擎与版本分组的规格信息。 **约束限制**：不涉及。datastore_type 与 datastore_version 都指定时只有一个元素。 **取值范围**：数组元素个数 0-64。 **默认取值**：不涉及，无匹配数据时返回空数组。

        :param datastores: The datastores of this ListFlavorsResponse.
        :type datastores: list[:class:`huaweicloudsdkcloudtable.v3.DatastoreFlavors`]
        """
        self._datastores = datastores

    @property
    def x_request_id(self):
        r"""Gets the x_request_id of this ListFlavorsResponse.

        :return: The x_request_id of this ListFlavorsResponse.
        :rtype: str
        """
        return self._x_request_id

    @x_request_id.setter
    def x_request_id(self, x_request_id):
        r"""Sets the x_request_id of this ListFlavorsResponse.

        :param x_request_id: The x_request_id of this ListFlavorsResponse.
        :type x_request_id: str
        """
        self._x_request_id = x_request_id

    def to_dict(self):
        import warnings
        warnings.warn("ListFlavorsResponse.to_dict() is deprecated and no longer maintained, "
                      "use to_json_object() to get the response content.", DeprecationWarning)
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
        if not isinstance(other, ListFlavorsResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
