# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ConvertPlantUml2DiagramRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'diagram_uuid': 'str',
        'is_clear': 'bool',
        'body': 'ConvertPlantUml2DiagramRequestBody'
    }

    attribute_map = {
        'diagram_uuid': 'diagramUUID',
        'is_clear': 'is_clear',
        'body': 'body'
    }

    def __init__(self, diagram_uuid=None, is_clear=None, body=None):
        r"""ConvertPlantUml2DiagramRequest

        The model defined in huaweicloud sdk

        :param diagram_uuid: diagramUUID
        :type diagram_uuid: str
        :param is_clear: 是否清空图中元素
        :type is_clear: bool
        :param body: Body of the ConvertPlantUml2DiagramRequest
        :type body: :class:`huaweicloudsdkcodeartsmodeling.v1.ConvertPlantUml2DiagramRequestBody`
        """
        
        

        self._diagram_uuid = None
        self._is_clear = None
        self._body = None
        self.discriminator = None

        if diagram_uuid is not None:
            self.diagram_uuid = diagram_uuid
        if is_clear is not None:
            self.is_clear = is_clear
        if body is not None:
            self.body = body

    @property
    def diagram_uuid(self):
        r"""Gets the diagram_uuid of this ConvertPlantUml2DiagramRequest.

        diagramUUID

        :return: The diagram_uuid of this ConvertPlantUml2DiagramRequest.
        :rtype: str
        """
        return self._diagram_uuid

    @diagram_uuid.setter
    def diagram_uuid(self, diagram_uuid):
        r"""Sets the diagram_uuid of this ConvertPlantUml2DiagramRequest.

        diagramUUID

        :param diagram_uuid: The diagram_uuid of this ConvertPlantUml2DiagramRequest.
        :type diagram_uuid: str
        """
        self._diagram_uuid = diagram_uuid

    @property
    def is_clear(self):
        r"""Gets the is_clear of this ConvertPlantUml2DiagramRequest.

        是否清空图中元素

        :return: The is_clear of this ConvertPlantUml2DiagramRequest.
        :rtype: bool
        """
        return self._is_clear

    @is_clear.setter
    def is_clear(self, is_clear):
        r"""Sets the is_clear of this ConvertPlantUml2DiagramRequest.

        是否清空图中元素

        :param is_clear: The is_clear of this ConvertPlantUml2DiagramRequest.
        :type is_clear: bool
        """
        self._is_clear = is_clear

    @property
    def body(self):
        r"""Gets the body of this ConvertPlantUml2DiagramRequest.

        :return: The body of this ConvertPlantUml2DiagramRequest.
        :rtype: :class:`huaweicloudsdkcodeartsmodeling.v1.ConvertPlantUml2DiagramRequestBody`
        """
        return self._body

    @body.setter
    def body(self, body):
        r"""Sets the body of this ConvertPlantUml2DiagramRequest.

        :param body: The body of this ConvertPlantUml2DiagramRequest.
        :type body: :class:`huaweicloudsdkcodeartsmodeling.v1.ConvertPlantUml2DiagramRequestBody`
        """
        self._body = body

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
        if not isinstance(other, ConvertPlantUml2DiagramRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
